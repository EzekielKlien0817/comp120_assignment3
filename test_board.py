import unittest
from board import Board


class TestBoard(unittest.TestCase):
    def setUp(self):
        self.board = Board()

    def test_valid_move(self):
        self.assertTrue(self.board.place_mark(0, "X"))
        self.assertEqual(self.board.get_cell(0), "X")

    def test_occupied_square(self):
        self.board.place_mark(0, "X")
        self.assertFalse(self.board.place_mark(0, "O"))
        self.assertEqual(self.board.get_cell(0), "X")

    def test_invalid_positions(self):
        for index in (-1, 9, 10, "1", 1.5, True):
            with self.subTest(index=index):
                self.assertFalse(self.board.place_mark(index, "X"))
        for index in range(9):
            self.assertEqual(self.board.get_cell(index), "")

    def test_invalid_symbol(self):
        for symbol in ("A", "", None, "x"):
            with self.subTest(symbol=symbol):
                self.assertFalse(self.board.place_mark(0, symbol))
        self.assertEqual(self.board.get_cell(0), "")

    def test_all_winning_lines(self):
        lines = [(0, 1, 2), (3, 4, 5), (6, 7, 8),
                 (0, 3, 6), (1, 4, 7), (2, 5, 8),
                 (0, 4, 8), (2, 4, 6)]
        for symbol in ("X", "O"):
            for positions in lines:
                with self.subTest(symbol=symbol, line=positions):
                    self.board.reset()
                    for index in positions:
                        self.assertTrue(self.board.place_mark(index, symbol))
                    self.assertEqual(self.board.check_winner(), symbol)

    def test_no_winner_on_empty_board(self):
        self.assertIsNone(self.board.check_winner())
        self.assertFalse(self.board.is_full())

    def test_draw(self):
        marks = ["X", "O", "X", "X", "O", "O", "O", "X", "X"]
        for index, symbol in enumerate(marks):
            self.assertTrue(self.board.place_mark(index, symbol))
        self.assertTrue(self.board.is_full())
        self.assertIsNone(self.board.check_winner())

    def test_move_after_win(self):
        for index in (0, 1, 2):
            self.board.place_mark(index, "X")
        self.assertFalse(self.board.place_mark(3, "O"))
        self.assertEqual(self.board.get_cell(3), "")

    def test_reset(self):
        for index in (0, 1, 2):
            self.board.place_mark(index, "X")
        self.board.reset()
        for index in range(9):
            self.assertEqual(self.board.get_cell(index), "")
        self.assertIsNone(self.board.check_winner())
        self.assertFalse(self.board.is_full())
        self.assertTrue(self.board.place_mark(0, "O"))


if __name__ == "__main__":
    unittest.main()
