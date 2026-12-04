
from abc import ABC, abstractmethod


class Player(ABC):
    def __init__(self, symbol):
        self.symbol = symbol

    @abstractmethod
    def draw(self, canvas, x, y):
        pass


class XPlayer(Player):
    def __init__(self):
        super().__init__("X")

    def draw(self, canvas, x, y):
        canvas.create_line(
            x - 30, y - 30, x + 30, y + 30,
            fill="black", width=4
        )
        canvas.create_line(
            x + 30, y - 30, x - 30, y + 30,
            fill="black", width=4
        )


class OPlayer(Player):
    def __init__(self):
        super().__init__("O")

    def draw(self, canvas, x, y):
        canvas.create_oval(
            x - 30, y - 30, x + 30, y + 30,
            outline="black", width=4
        )
