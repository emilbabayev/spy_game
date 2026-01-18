import random
from typing import Set

from messages import game_already_started_msg, not_enough_players_msg
from repository.player import Player
from repository.words import Words, words
from aiogram.types import User, Chat
from settings import settings


class Game:
    def __init__(self, chat: Chat):
        self.chat = chat
        self.players: Set[Player] = set()
        self.status = 'pending'
        self.word = random.choice(words.get())

    def repr_players(self):
        return f'{[str(player) for player in self.players]}'[1:-1]

    def join(self, user: User):
        player = Player(
            id=user.id,
            name=user.full_name,
            username=user.username,
            mention=user.mention_html(user.full_name)
        )
        self.players.add(player)
        return player

    async def start(self):
        if len(self.players) < settings.min_players:
            raise ValueError(not_enough_players_msg)

        elif self.status == 'pending':
            self.status = 'started'
            self._init_words()
            await self._send_words()

        elif self.status == 'started':
            raise ValueError(game_already_started_msg)

    async def _send_words(self):
        for player in self.players:
            await self.chat.bot.send_message(player.id, player.word)

    def _init_words(self):
        for player in self.players:
            player.word = self.word

        random_player = random.choice(list(self.players))
        random_player.word = Words.spy
