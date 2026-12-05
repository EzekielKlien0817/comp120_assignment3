
import tkinter as tk
from board import Board
from player import XPlayer, OPlayer


class Game:
    def __init__(self, window):
        self.window = window
        self.window.title("Tic-Tac-Toe")
        self.window.resizable(False, False)
        self.window.configure(bg="white")

        self.board = Board()
        self.players = [XPlayer(), OPlayer()]
        self.current_player = 0
        self.game_over = False

        self.status = tk.Label(
            window,
            text="Player X's turn",
            font=("Arial", 16),
            bg="white",
            fg="black"
        )
        self.status.pack(pady=15)

        self.canvas = tk.Canvas(
            window,
            width=300,
            height=300,
            bg="white",
            highlightthickness=0
        )
        self.canvas.pack(padx=20)

        self.canvas.bind("<Button-1>", self.play_turn)

        self.restart_button = tk.Button(
            window,
            text="Restart",
            command=self.restart,
            bg="white",
            fg="black",
            font=("Arial", 12)
        )
        self.restart_button.pack(pady=15)

        self.draw_board()

    def draw_board(self):
        self.canvas.delete("all")

        for i in range(1, 3):
            self.canvas.create_line(
                i * 100, 0, i * 100, 300,
                fill="black", width=2
            )
            self.canvas.create_line(
                0, i * 100, 300, i * 100,
                fill="black", width=2
            )

    def play_turn(self, event):
        if self.game_over:
            return

        row = event.y // 100
        col = event.x // 100

        if not (0 <= row < 3 and 0 <= col < 3):
            return

        index = row * 3 + col
        player = self.players[self.current_player]

        if not self.board.place_mark(index, player.symbol):
            self.status.config(
                text=f"Square occupied! {player.symbol}'s turn"
            )
            return

        x = col * 100 + 50
        y = row * 100 + 50

        player.draw(self.canvas, x, y)

        winner = self.board.check_winner()

        if winner:
            self.status.config(text=f"Player {winner} wins!")
            self.game_over = True

        elif self.board.is_full():
            self.status.config(text="It's a draw!")
            self.game_over = True

        else:
            self.current_player = 1 - self.current_player
            symbol = self.players[self.current_player].symbol
            self.status.config(text=f"Player {symbol}'s turn")

    def restart(self):
        self.board.reset()
        self.current_player = 0
        self.game_over = False
        self.status.config(text="Player X's turn")
        self.draw_board()
