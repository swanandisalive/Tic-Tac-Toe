import tkinter as tk
from tkinter import font, messagebox

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe")
        self.root.resizable(False, False)

        self.current_player = "X"
        self.board = [["" for _ in range(3)] for _ in range(3)]
        self.winner = None

        # define fonts
        self.button_font = font.Font(family='Helvetica', size=24, weight='bold')
        self.status_font = font.Font(family='Helvetica', size=14)

        # Create UI elements
        self.create_widgets()

    def create_widgets(self):
        """Create and layout the game board and status widgets."""
        main_frame = tk.Frame(self.root, padx=10, pady=10)
        main_frame.pack()

        # Create the status label - CORRECTED VARIABLE NAME
        self.status_label = tk.Label(
            main_frame,
            text=f"Player {self.current_player}'s turn",
            font=self.status_font,
            pady=10
        )
        self.status_label.grid(row=0, column=0, columnspan=3)

        # create the game board frame
        board_frame = tk.Frame(main_frame, bd=2, relief=tk.GROOVE)
        board_frame.grid(row=1, column=0, columnspan=3)

        self.buttons = [[None for _ in range(3)] for _ in range(3)]
        for row in range(3):
            for col in range(3):
                # CORRECTED VARIABLE NAME self.buttons
                self.buttons[row][col] = tk.Button(
                    board_frame, text="",
                    font=self.button_font, width=5, height=2,
                    # Use a lambda to pass row/col to the click handler
                    command=lambda r=row, c=col: self.on_square_click(r, c)
                )
                self.buttons[row][col].grid(row=row, column=col)

        # Create the reset button
        reset_button = tk.Button(
            main_frame, text="Restart Game", font=self.status_font,
            command=self.reset_game
        )
        reset_button.grid(row=2, column=0, columnspan=3, pady=10)

    def on_square_click(self, row, col):
        """Handle a square being clicked."""
        # Check if the square is already taken or if there's a winner
        if self.board[row][col] != "" or self.winner:
            return

        # Update the board and the button
        self.board[row][col] = self.current_player
        self.buttons[row][col].config(text=self.current_player)

        # Check for a winner
        if self.check_winner(self.current_player):
            self.winner = self.current_player
            self.status_label.config(text=f"Player {self.winner} wins!")
            messagebox.showinfo("Game Over", f"Congratulations! Player {self.winner} has won!")
        # Check draw
        elif self.check_draw():
            self.status_label.config(text="It's a draw!")
            messagebox.showinfo("Game Over", "It's a draw!")
        # if the game is still going, switch players
        else:
            self.current_player = "O" if self.current_player == "X" else "X"
            self.status_label.config(text=f"Player {self.current_player}'s turn")

    def check_winner(self, player):
        """Check all winning conditions for the player."""
        # Check rows
        for row in range(3):
            # CORRECTED VARIABLE NAME self.board
            if all(self.board[row][col] == player for col in range(3)):
                return True
        # Check columns
        for col in range(3):
            if all(self.board[row][col] == player for row in range(3)):
                return True
        # Check diagonals
        if all(self.board[i][i] == player for i in range(3)) or \
           all(self.board[i][2 - i] == player for i in range(3)):
            return True
        return False

    def check_draw(self):
        """Check if the game is a draw (all squares are filled)."""
        return all(self.board[row][col] != "" for row in range(3) for col in range(3))

    def reset_game(self):
        """Resets the game to its initial state."""
        self.current_player = "X"
        self.winner = None
        self.board = [["" for _ in range(3)] for _ in range(3)]
        self.status_label.config(text=f"Player {self.current_player}'s turn")

        for row in range(3):
            for col in range(3):
                self.buttons[row][col].config(text="")


if __name__ == "__main__":
    root = tk.Tk()
    game = TicTacToe(root)
    root.mainloop()


