from stats import GameStats
import tkinter as tk
import math
import time

from game import ConnectFour, ROW_COUNT, COLUMN_COUNT, PLAYER_PIECE, AI_PIECE
from ai import (
    minimax,
    alphabeta,
    DEPTH,
    reset_node_count,
    get_node_count,
)

SQUARESIZE = 100


class ConnectFourGUI:
    def __init__(self):
        self.game = ConnectFour()
        self.window = tk.Tk()
        self.window.title("Connect Four AI Experiment")

        self.turn_label = tk.Label(self.window, text="Player Turn", font=("Arial", 18))
        self.turn_label.pack()

        self.algorithm_var = tk.StringVar(value="AlphaBeta")
        tk.Label(self.window, text="Algorithm:").pack()
        tk.OptionMenu(
          self.window,
          self.algorithm_var,
          "Minimax",
          "AlphaBeta",
          "AlphaBeta+MoveOrdering"
        ).pack()

        self.stats = GameStats()
        self.stats_label = tk.Label(self.window, text="", font=("Arial", 12))
        self.stats_label.pack()

        self.canvas = tk.Canvas(
            self.window,
            width=COLUMN_COUNT * SQUARESIZE,
            height=(ROW_COUNT + 1) * SQUARESIZE,
            bg="blue",
        )
        self.canvas.pack()

        self.turn = PLAYER_PIECE
        self.game_over = False

        self.total_time = 0
        self.total_nodes = 0
        self.move_count = 0

        self.player_moves = []

        self.draw_board()
        self.canvas.bind("<Button-1>", self.player_move)

    # Oyun tahtasını çiz
    def draw_board(self):
        self.canvas.delete("all")
        for c in range(COLUMN_COUNT):
            for r in range(ROW_COUNT):
                board_value = self.game.board[r][c]
                display_row = ROW_COUNT - 1 - r

                x = c * SQUARESIZE
                y = (display_row + 1) * SQUARESIZE

                self.canvas.create_rectangle(
                    x, y, x + SQUARESIZE, y + SQUARESIZE, fill="blue"
                )

                color = "white"
                if board_value == PLAYER_PIECE:
                    color = "red"
                elif board_value == AI_PIECE:
                    color = "yellow"

                self.canvas.create_oval(
                    x + 5, y + 5,
                    x + SQUARESIZE - 5,
                    y + SQUARESIZE - 5,
                    fill=color
                )

    # Player Hamlesi
    def player_move(self, event):
        if self.game_over or self.turn != PLAYER_PIECE:
            return

        col = event.x // SQUARESIZE

        if self.game.is_valid_location(col):
            row = self.game.get_next_open_row(col)
            self.game.drop_piece(row, col, PLAYER_PIECE)
            self.player_moves.append(col)

            if self.game.winning_move(PLAYER_PIECE):
                self.end_game("Player Wins!")
                return
            
            self.turn = AI_PIECE
            self.turn_label.config(text="AI Thinking...")
            self.draw_board()
            self.window.after(500, self.ai_move)

    # AI Hamlesi
    def ai_move(self):
        reset_node_count()
        start_time = time.time()

        if self.algorithm_var.get() == "Minimax":
            col, _ = minimax(self.game.board.copy(), DEPTH, True)
        elif self.algorithm_var.get() == "AlphaBeta":
            col, _ = alphabeta(self.game.board.copy(), DEPTH, -math.inf, math.inf, True, use_move_ordering=False)
        elif self.algorithm_var.get() == "AlphaBeta+MoveOrdering":
            col, _ = alphabeta(self.game.board.copy(), DEPTH, -math.inf, math.inf, True, use_move_ordering=True)

        end_time = time.time()

        decision_time = end_time - start_time
        nodes = get_node_count()

        self.stats.add_move(decision_time, nodes)

        self.total_time += decision_time
        self.total_nodes += nodes
        self.move_count += 1

        if col is not None and self.game.is_valid_location(col):
            row = self.game.get_next_open_row(col)
            self.game.drop_piece(row, col, AI_PIECE)

            if self.game.winning_move(AI_PIECE):
                self.end_game("AI Wins!")
                return

        self.turn = PLAYER_PIECE
        self.turn_label.config(text="Player Turn")
        self.stats_label.config(
            text=f"Last Move → Time: {round(decision_time,4)}s | Nodes: {nodes}"
        )

        self.draw_board()

    # Oyun Sonu
    def end_game(self, message):
        self.game_over = True

        summary = self.stats.get_summary()

        self.turn_label.config(text=message)

        report_text = (
            f"Game Summary\n\n"
            f"Total Moves: {summary['total_moves']}\n"
            f"Total Time: {round(summary['total_time'],4)} sec\n"
            f"Total Nodes: {summary['total_nodes']}\n\n"
            f"Average Time per Move: {round(summary['avg_time'],4)} sec\n"
            f"Average Nodes per Move: {int(summary['avg_nodes'])}"
        )

        self.stats_label.config(text=report_text)

        self.draw_board()

        # Grafik çiz
        self.stats.plot_and_save(self.algorithm_var.get())
        with open("results/player_moves.txt","w") as f:
            f.write(str(self.player_moves))

    def start(self):
        self.window.mainloop()