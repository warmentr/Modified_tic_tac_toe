import tkinter as tk

BOARD_SIZE = 5
WIN_LENGTH = 4
PLAYERS = ["X", "O", "Δ"]

class TicTacToeUI:
    def __init__(self, root):
        self.root = root
        self.root.title("5x5 Tic-Tac-Toe (3 Players, 4-in-a-row)")

        # Turn indicator
        self.turn_label = tk.Label(root, font=("Arial", 14))
        self.turn_label.grid(row=0, column=0, columnspan=BOARD_SIZE, pady=10)

        # Game buttons
        self.buttons = []
        for r in range(BOARD_SIZE):
            row_buttons = []
            for c in range(BOARD_SIZE):
                btn = tk.Button(
                    root,
                    text=" ",
                    width=4,
                    height=2,
                    font=("Arial", 20),
                    command=lambda r=r, c=c: self.make_move(r, c)
                )
                btn.grid(row=r + 1, column=c)
                row_buttons.append(btn)
            self.buttons.append(row_buttons)

        # Reset button (hidden until game ends)
        self.reset_button = tk.Button(
            root,
            text="Reset Game",
            font=("Arial", 12),
            command=self.reset_game
        )
        self.reset_button.grid(
            row=BOARD_SIZE + 2,
            column=0,
            columnspan=BOARD_SIZE,
            pady=8
        )
        self.reset_button.grid_remove()

        # Instructions
        instructions_text = (
            "How to Play:\n"
            "• This is a modified Tic-Tac-Toe game played on a 5×5 board.\n"
            "• There are 3 players: X, O, and Δ.\n"
            "• Players take turns clicking an empty square to place their symbol.\n"
            "• The first player to get 4 of their symbols in a row\n"
            "  (horizontal, vertical, or diagonal) wins.\n"
            "• If the board fills with no winner, the game is a draw."
        )

        self.instructions_label = tk.Label(
            root,
            text=instructions_text,
            font=("Arial", 10),
            justify="left",
            wraplength=350
        )
        self.instructions_label.grid(
            row=BOARD_SIZE + 3,
            column=0,
            columnspan=BOARD_SIZE,
            pady=10
        )

        self.reset_game()

    def reset_game(self):
        self.board = [[" " for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]
        self.current_player = 0
        self.game_over = False

        self.turn_label.config(
            text=f"Player {PLAYERS[self.current_player]}'s turn"
        )

        for r in range(BOARD_SIZE):
            for c in range(BOARD_SIZE):
                self.buttons[r][c].config(text=" ", state=tk.NORMAL)

        self.reset_button.grid_remove()

    def make_move(self, row, col):
        if self.game_over:
            return
        if self.board[row][col] != " ":
            return

        player = PLAYERS[self.current_player]
        self.board[row][col] = player
        self.buttons[row][col].config(text=player)

        if self.check_winner(player):
            self.game_over = True
            self.turn_label.config(text=f"Player {player} wins!")
            self.end_game()
            return

        if self.is_board_full():
            self.game_over = True
            self.turn_label.config(text="It's a draw!")
            self.end_game()
            return

        self.current_player = (self.current_player + 1) % len(PLAYERS)
        self.turn_label.config(
            text=f"Player {PLAYERS[self.current_player]}'s turn"
        )

    def end_game(self):
        for r in range(BOARD_SIZE):
            for c in range(BOARD_SIZE):
                self.buttons[r][c].config(state=tk.DISABLED)
        self.reset_button.grid()

    def check_winner(self, player):
        directions = [(0, 1), (1, 0), (1, 1), (1, -1)]

        for r in range(BOARD_SIZE):
            for c in range(BOARD_SIZE):
                if self.board[r][c] != player:
                    continue
                for dr, dc in directions:
                    count = 0
                    for k in range(WIN_LENGTH):
                        nr = r + dr * k
                        nc = c + dc * k
                        if 0 <= nr < BOARD_SIZE and 0 <= nc < BOARD_SIZE:
                            if self.board[nr][nc] == player:
                                count += 1
                            else:
                                break
                        else:
                            break
                    if count == WIN_LENGTH:
                        return True
        return False

    def is_board_full(self):
        return all(cell != " " for row in self.board for cell in row)


if __name__ == "__main__":
    root = tk.Tk()
    TicTacToeUI(root)
    root.mainloop()
