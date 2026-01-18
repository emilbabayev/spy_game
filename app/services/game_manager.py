from aiogram.types import Chat

from messages import game_already_started_msg, recruiting_already_started_msg
from services.game import Game


class GameManager:
    def __init__(self):
        self.games = {}  # chat -> Game
        self.message = None

    def create_game(self, chat: Chat):
        if chat not in self.games:
            self.games[chat] = Game(chat=chat)
            return

        game = self.get_game(chat)
        if game.status == 'pending':
            raise ValueError(recruiting_already_started_msg)

        if game.status == 'started':
            raise ValueError(game_already_started_msg)

    def get_game(self, chat: Chat) -> Game:
        return self.games.get(chat)

    def delete_game(self, chat: Chat):
        self.games.pop(chat)

game_manager = GameManager()