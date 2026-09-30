from sudoku.board import SudokuBoard


class SudokuSolver:
    """Solves Sudoku boards using backtracking."""

    def solve(self, board):
        """
        Solve the given Sudoku board using backtracking.

        The board is modified in place.

        Returns:
            bool: True if the board can be solved,
            otherwise False.
        """

        # Validate the initial puzzle once.
        if not board.is_valid_board():
            return False

        return self._solve_recursive(board)

    def _solve_recursive(self, board):
        """Recursively solve the Sudoku board."""

        empty_cell = board.find_empty_cell()

        # No empty cells means the puzzle is solved.
        if empty_cell is None:
            return True

        row, col = empty_cell

        # Try numbers 1 through 9.
        for number in range(1, 10):

            if board.is_valid_move(
                row,
                col,
                number,
            ):

                board.set(
                    row,
                    col,
                    number,
                )

                if self._solve_recursive(
                    board
                ):
                    return True

                # Backtrack.
                board.set(
                    row,
                    col,
                    SudokuBoard.EMPTY,
                )

        return False