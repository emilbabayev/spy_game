
class Player:
    _instances = {}

    def __new__(cls, id: int, name: str, username: str, mention: str, word: str = ''):
        if id not in cls._instances:
            instance = super().__new__(cls)
            cls._instances[id] = instance
            return instance
        return cls._instances[id]

    def __init__(self, id: int, name: str, username: str, mention: str, word: str = ''):
        if hasattr(self, '_initialized'):
            return

        self.id = id
        self.full_name = name
        self.username = username
        self.mention = mention
        self.word = word

    def __repr__(self):
        return (f"Player(id={self.id}, name='{self.full_name},"
                f"username='{self.username}', mention='{self.mention},"
                f"word='{self.word}')")

    def __str__(self):
        return f"{self.mention}"