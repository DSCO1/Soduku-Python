import random

from sudoku.board import SudokuBoard
from sudoku.solver import SudokuSolver


class SudokuGenerator:
    """Generates Sudoku puzzles with different difficulty levels."""

    DIFFICULTY_REMOVALS = {
        "easy": 35,
        "medium": 45,
        "hard": 55,
    }

    def __init__(self):
        self.solver = SudokuSolver()

    def generate(self, difficulty="medium"):
        """
        Generate a Sudoku puzzle.

        Args:
            difficulty: Puzzle difficulty - easy, medium, or hard.

        Returns:
            SudokuBoard: A generated Sudoku puzzle.

        Raises:
            ValueError: If the difficulty is invalid.
        """

        if not isinstance(difficulty, str):
            raise ValueError(
                "Difficulty must be 'easy', 'medium', or 'hard'."
            )

        difficulty = difficulty.lower()

        if difficulty not in self.DIFFICULTY_REMOVALS:
            raise ValueError(
                "Difficulty must be 'easy', 'medium', or 'hard'."
            )

        # Step 1: Generate a completely solved Sudoku.
        solved_grid = self._generate_complete_grid()

        # Step 2: Copy the solved grid so that the original
        # solution remains unchanged.
        puzzle_grid = [row[:] for row in solved_grid]

        # Step 3: Remove cells according to difficulty.
        cells_to_remove = self.DIFFICULTY_REMOVALS[difficulty]

        positions = [
            (row, col)
            for row in range(SudokuBoard.SIZE)
            for col in range(SudokuBoard.SIZE)
        ]

        random.shuffle(positions)

        for row, col in positions[:cells_to_remove]:
            puzzle_grid[row][col] = SudokuBoard.EMPTY

        return SudokuBoard(puzzle_grid)

    def _generate_complete_grid(self):
        """Generate a completely solved Sudoku grid."""

        empty_grid = [
            [SudokuBoard.EMPTY for _ in range(SudokuBoard.SIZE)]
            for _ in range(SudokuBoard.SIZE)
        ]

        board = SudokuBoard(empty_grid)

        self._fill_board(board)

        return [row[:] for row in board.grid]

    def _fill_board(self, board):
        """Fill the board using randomized backtracking."""

        empty_cell = board.find_empty_cell()

        if empty_cell is None:
            return True

        row, col = empty_cell

        numbers = list(range(1, SudokuBoard.SIZE + 1))
        random.shuffle(numbers)

        for number in numbers:

            if board.is_valid_move(row, col, number):
                board.set(row, col, number)

                if self._fill_board(board):
                    return True

                # Backtrack if this number does not lead
                # to a complete solution.
                board.set(row, col, SudokuBoard.EMPTY)

        return False