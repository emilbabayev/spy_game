from aiogram import Router, F
from aiogram.exceptions import TelegramBadRequest
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from keyboards.join_game import keyboard
from messages import recruiting_msg, new_game_first_msg, entered_the_game_msg, game_over_msg
from services.game_manager import game_manager


router = Router()

@router.message(Command('new'))
async def start_recruiting(message: Message):
    try:
        game_manager.create_game(
            chat=message.chat,
        )
    except ValueError as e:
        await message.answer(f'{e}')
    else:
        game_msg = await message.answer(
            text=recruiting_msg,
            reply_markup=keyboard
        )
        game_manager.message = game_msg

@router.message(Command('start'))
async def start_game(message: Message):
    game = game_manager.get_game(chat=message.chat)

    if game is None:
        await message.answer(new_game_first_msg)

    else:
        try:
            await game.start()
        except ValueError as e:
            await message.answer(f'{e}')
        else:
            await message.bot.delete_message(
                chat_id=message.chat.id,
                message_id=game_manager.message.message_id
            )

@router.message(Command('end'))
async def end_game(message: Message):
    game = game_manager.get_game(chat=message.chat)

    if game is None:
        await message.answer(new_game_first_msg)

    else:
        game_manager.delete_game(message.chat)
        if game.status == 'pending':
            await message.bot.delete_message(
                chat_id=message.chat.id,
                message_id=game_manager.message.message_id
            )
        await message.answer(game_over_msg)

@router.callback_query(F.data == 'join_game')
async def join_game_handler(callback: CallbackQuery):
    game = game_manager.get_game(chat=callback.message.chat)
    user = callback.from_user

    game.join(user)
    await callback.answer(entered_the_game_msg)

    try:
        await callback.message.edit_text(
            text=''.join([recruiting_msg, game.repr_players()]),
            reply_markup=keyboard,
            parse_mode='HTML'
        )
    except TelegramBadRequest:
        pass