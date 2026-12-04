
class Board:
    def __init__(self):
        self.__cells = [""] * 9

    def get_cell(self, index):
        return self.__cells[index]

    def place_mark(self, index, symbol):
        if self.__cells[index] == "":
            self.__cells[index] = symbol
            return True
        return False

    def check_winner(self):
        winning_combinations = [
            (0, 1, 2),
            (3, 4, 5),
            (6, 7, 8),
            (0, 3, 6),
            (1, 4, 7),
            (2, 5, 8),
            (0, 4, 8),
            (2, 4, 6)
        ]

        for a, b, c in winning_combinations:
            if self.__cells[a] == self.__cells[b] == self.__cells[c] != "":
                return self.__cells[a]

        return None

    def is_full(self):
        return "" not in self.__cells

    def reset(self):
        self.__cells = [""] * 9
