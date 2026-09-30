from copy import deepcopy


class SudokuBoard:
    """Represents a 9x9 Sudoku board."""

    SIZE = 9
    BOX_SIZE = 3
    EMPTY = 0

    def __init__(self, grid):
        """Initialize the Sudoku board."""

        if not self._is_valid_grid_structure(grid):
            raise ValueError("Grid must be a 9x9 matrix.")

        if not self._has_valid_cell_values(grid):
            raise ValueError(
                "Grid values must be integers between 0 and 9."
            )

        self.grid = deepcopy(grid)
        self.original_grid = deepcopy(grid)

    # =========================================================
    # VALIDATION
    # =========================================================

    @classmethod
    def _is_valid_grid_structure(cls, grid):
        """Check whether the provided grid is a 9x9 matrix."""

        return (
            isinstance(grid, list)
            and len(grid) == cls.SIZE
            and all(
                isinstance(row, list)
                and len(row) == cls.SIZE
                for row in grid
            )
        )

    @classmethod
    def _has_valid_cell_values(cls, grid):
        """Check that every cell contains an integer from 0 to 9."""

        for row in grid:
            for value in row:

                # bool is a subclass of int in Python,
                # so explicitly reject it.
                if isinstance(value, bool):
                    return False

                if not isinstance(value, int):
                    return False

                if not cls.EMPTY <= value <= 9:
                    return False

        return True

    def _validate_position(self, row, col):
        """Validate a row and column position."""

        if (
            isinstance(row, bool)
            or isinstance(col, bool)
            or not isinstance(row, int)
            or not isinstance(col, int)
            or not 0 <= row < self.SIZE
            or not 0 <= col < self.SIZE
        ):
            raise IndexError(
                "Row and column must be between 0 and 8."
            )

    # =========================================================
    # BASIC BOARD OPERATIONS
    # =========================================================

    def get(self, row, col):
        """Return the value at a specific cell."""

        self._validate_position(row, col)

        return self.grid[row][col]

    def set(self, row, col, value):
        """Set a value in a cell."""

        self._validate_position(row, col)

        if (
            isinstance(value, bool)
            or not isinstance(value, int)
            or not 0 <= value <= 9
        ):
            raise ValueError(
                "Cell value must be an integer between 0 and 9."
            )

        self.grid[row][col] = value

    def is_fixed(self, row, col):
        """Return True if the cell was part of the original puzzle."""

        self._validate_position(row, col)

        return (
            self.original_grid[row][col]
            != self.EMPTY
        )

    def is_empty(self, row, col):
        """Return True if a cell is empty."""

        return self.get(row, col) == self.EMPTY

    # =========================================================
    # SUDOKU VALIDATION
    # =========================================================

    def is_valid_move(self, row, col, value):
        """
        Check whether placing 'value' at (row, col)
        follows Sudoku rules.
        """

        self._validate_position(row, col)

        # A valid Sudoku value must be an integer 1-9.
        if (
            isinstance(value, bool)
            or not isinstance(value, int)
            or not 1 <= value <= 9
        ):
            return False

        # -----------------------------------------------------
        # ROW CHECK
        # -----------------------------------------------------

        for current_col in range(self.SIZE):

            if current_col == col:
                continue

            if self.grid[row][current_col] == value:
                return False

        # -----------------------------------------------------
        # COLUMN CHECK
        # -----------------------------------------------------

        for current_row in range(self.SIZE):

            if current_row == row:
                continue

            if self.grid[current_row][col] == value:
                return False

        # -----------------------------------------------------
        # 3x3 BOX CHECK
        # -----------------------------------------------------

        box_start_row = (
            row // self.BOX_SIZE
        ) * self.BOX_SIZE

        box_start_col = (
            col // self.BOX_SIZE
        ) * self.BOX_SIZE

        for current_row in range(
            box_start_row,
            box_start_row + self.BOX_SIZE,
        ):

            for current_col in range(
                box_start_col,
                box_start_col + self.BOX_SIZE,
            ):

                if (
                    current_row == row
                    and current_col == col
                ):
                    continue

                if (
                    self.grid[current_row][current_col]
                    == value
                ):
                    return False

        return True

    def is_valid_board(self):
        """
        Return True if the current board satisfies
        all Sudoku constraints.

        Empty cells are allowed.
        """

        for row in range(self.SIZE):

            for col in range(self.SIZE):

                value = self.grid[row][col]

                if value == self.EMPTY:
                    continue

                # Temporarily check whether this value
                # conflicts with the rest of its row,
                # column, or box.
                if not self.is_valid_move(
                    row,
                    col,
                    value,
                ):
                    return False

        return True

    # =========================================================
    # SEARCH / COMPLETION
    # =========================================================

    def find_empty_cell(self):
        """Return the first empty cell as (row, column)."""

        for row in range(self.SIZE):

            for col in range(self.SIZE):

                if (
                    self.grid[row][col]
                    == self.EMPTY
                ):
                    return row, col

        return None

    def is_complete(self):
        """
        Return True if the board is completely filled
        and satisfies all Sudoku constraints.
        """

        if self.find_empty_cell() is not None:
            return False

        return self.is_valid_board()

    # =========================================================
    # RESET / COPY
    # =========================================================

    def reset(self):
        """Reset the board to its original puzzle state."""

        self.grid = deepcopy(
            self.original_grid
        )

    def copy(self):
        """Return an independent copy of the board."""

        new_board = SudokuBoard(
            self.original_grid
        )

        new_board.grid = deepcopy(
            self.grid
        )

        return new_board

    # =========================================================
    # REPRESENTATION
    # =========================================================

    def __str__(self):
        """Return a readable representation of the board."""

        rows = []

        for row in self.grid:

            rows.append(
                " ".join(
                    str(value)
                    if value != self.EMPTY
                    else "."
                    for value in row
                )
            )

        return "\n".join(rows)