import tkinter as tk

from ui.app import SudokuApp


def main():
    """Start the Sudoku application."""

    root = tk.Tk()

    SudokuApp(root)

    root.mainloop()


if __name__ == "__main__":
    main()