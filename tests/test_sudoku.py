import pytest

from sudoku.board import SudokuBoard
from sudoku.solver import SudokuSolver
from sudoku.generator import SudokuGenerator


TEST_GRID = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9],
]


INVALID_COMPLETE_GRID = [
    [1, 1, 2, 3, 4, 5, 6, 7, 8],
    [3, 4, 5, 6, 7, 8, 9, 1, 2],
    [6, 7, 8, 9, 1, 2, 3, 4, 5],
    [2, 3, 4, 5, 6, 7, 8, 9, 1],
    [5, 6, 7, 8, 9, 1, 2, 3, 4],
    [8, 9, 1, 2, 3, 4, 5, 6, 7],
    [4, 5, 6, 7, 8, 9, 1, 2, 3],
    [7, 8, 9, 1, 2, 3, 4, 5, 6],
    [9, 2, 3, 4, 5, 6, 7, 8, 9],
]


# ============================================================
# Board Tests
# ============================================================

def test_board_creation():
    board = SudokuBoard(TEST_GRID)

    assert board.get(0, 0) == 5
    assert board.get(0, 2) == 0


def test_empty_cell():
    board = SudokuBoard(TEST_GRID)

    assert board.is_empty(0, 2)
    assert not board.is_empty(0, 0)


def test_fixed_cell():
    board = SudokuBoard(TEST_GRID)

    assert board.is_fixed(0, 0)
    assert not board.is_fixed(0, 2)


def test_valid_move():
    board = SudokuBoard(TEST_GRID)

    assert board.is_valid_move(0, 2, 4)


def test_invalid_row_move():
    board = SudokuBoard(TEST_GRID)

    assert not board.is_valid_move(0, 2, 5)


def test_invalid_column_move():
    board = SudokuBoard(TEST_GRID)

    assert not board.is_valid_move(0, 2, 8)


def test_invalid_box_move():
    board = SudokuBoard(TEST_GRID)

    assert not board.is_valid_move(0, 2, 9)


def test_invalid_move_value():
    board = SudokuBoard(TEST_GRID)

    assert not board.is_valid_move(0, 2, 0)
    assert not board.is_valid_move(0, 2, 10)
    assert not board.is_valid_move(0, 2, "4")


def test_reset():
    board = SudokuBoard(TEST_GRID)

    board.set(0, 2, 4)
    assert board.get(0, 2) == 4

    board.reset()

    assert board.get(0, 2) == 0


def test_invalid_grid_structure():
    with pytest.raises(ValueError):
        SudokuBoard([[0, 0, 0]])


def test_invalid_cell_value_in_grid():
    invalid_grid = [row[:] for row in TEST_GRID]
    invalid_grid[0][0] = 10

    with pytest.raises(ValueError):
        SudokuBoard(invalid_grid)


def test_non_integer_cell_value_in_grid():
    invalid_grid = [row[:] for row in TEST_GRID]
    invalid_grid[0][0] = "5"

    with pytest.raises(ValueError):
        SudokuBoard(invalid_grid)


def test_copy_is_independent():
    board = SudokuBoard(TEST_GRID)

    board.set(0, 2, 4)

    copied_board = board.copy()

    copied_board.set(0, 2, 7)

    assert board.get(0, 2) == 4
    assert copied_board.get(0, 2) == 7


def test_copy_preserves_fixed_cells():
    board = SudokuBoard(TEST_GRID)

    board.set(0, 2, 4)

    copied_board = board.copy()

    assert copied_board.is_fixed(0, 0)
    assert not copied_board.is_fixed(0, 2)


def test_invalid_complete_board_is_not_complete():
    board = SudokuBoard(INVALID_COMPLETE_GRID)

    assert not board.is_complete()
    assert not board.is_valid_board()


# ============================================================
# Solver Tests
# ============================================================

def test_solver_solves_puzzle():
    board = SudokuBoard(TEST_GRID)
    solver = SudokuSolver()

    result = solver.solve(board)

    assert result is True
    assert board.is_complete()


def test_solver_produces_valid_sudoku_solution():
    board = SudokuBoard(TEST_GRID)
    solver = SudokuSolver()

    result = solver.solve(board)

    assert result is True

    # Check every row.
    for row in range(9):
        values = [board.get(row, col) for col in range(9)]
        assert sorted(values) == list(range(1, 10))

    # Check every column.
    for col in range(9):
        values = [board.get(row, col) for row in range(9)]
        assert sorted(values) == list(range(1, 10))

    # Check every 3x3 box.
    for box_row in range(0, 9, 3):
        for box_col in range(0, 9, 3):
            values = []

            for row in range(box_row, box_row + 3):
                for col in range(box_col, box_col + 3):
                    values.append(board.get(row, col))

            assert sorted(values) == list(range(1, 10))


def test_solver_preserves_original_cells():
    board = SudokuBoard(TEST_GRID)
    solver = SudokuSolver()

    result = solver.solve(board)

    assert result is True

    assert board.get(0, 0) == 5
    assert board.get(0, 1) == 3
    assert board.get(0, 4) == 7


def test_solver_rejects_invalid_board():
    invalid_grid = [row[:] for row in TEST_GRID]

    # Create a duplicate value in the first row.
    invalid_grid[0][2] = 5

    board = SudokuBoard(invalid_grid)
    solver = SudokuSolver()

    assert solver.solve(board) is False


# ============================================================
# Generator Tests
# ============================================================

def test_generate_easy_puzzle():
    generator = SudokuGenerator()

    board = generator.generate("easy")

    assert len(board.grid) == 9
    assert all(len(row) == 9 for row in board.grid)


def test_generate_medium_puzzle():
    generator = SudokuGenerator()

    board = generator.generate("medium")

    assert len(board.grid) == 9
    assert all(len(row) == 9 for row in board.grid)


def test_generate_hard_puzzle():
    generator = SudokuGenerator()

    board = generator.generate("hard")

    assert len(board.grid) == 9
    assert all(len(row) == 9 for row in board.grid)


def test_generated_puzzle_is_solvable():
    generator = SudokuGenerator()
    solver = SudokuSolver()

    board = generator.generate("medium")

    result = solver.solve(board)

    assert result is True
    assert board.is_complete()


def test_invalid_difficulty():
    generator = SudokuGenerator()

    with pytest.raises(ValueError):
        generator.generate("extreme")


def test_non_string_difficulty():
    generator = SudokuGenerator()

    with pytest.raises(ValueError):
        generator.generate(None)


def test_generated_puzzle_has_expected_empty_cells():
    generator = SudokuGenerator()

    expected_empty_cells = {
        "easy": 35,
        "medium": 45,
        "hard": 55,
    }

    for difficulty, expected in expected_empty_cells.items():
        board = generator.generate(difficulty)

        empty_cells = sum(
            1
            for row in range(9)
            for col in range(9)
            if board.get(row, col) == 0
        )

        assert empty_cells == expected


def test_generated_puzzle_has_no_duplicates():
    generator = SudokuGenerator()

    for _ in range(20):
        board = generator.generate("medium")

        # Check rows.
        for row in range(9):
            values = [
                board.get(row, col)
                for col in range(9)
                if board.get(row, col) != 0
            ]

            assert len(values) == len(set(values))

        # Check columns.
        for col in range(9):
            values = [
                board.get(row, col)
                for row in range(9)
                if board.get(row, col) != 0
            ]

            assert len(values) == len(set(values))

        # Check 3x3 boxes.
        for box_row in range(0, 9, 3):
            for box_col in range(0, 9, 3):
                values = []

                for row in range(box_row, box_row + 3):
                    for col in range(box_col, box_col + 3):
                        value = board.get(row, col)

                        if value != 0:
                            values.append(value)

                assert len(values) == len(set(values))


def test_solver_produces_valid_solution_for_generated_puzzle():
    generator = SudokuGenerator()
    solver = SudokuSolver()

    board = generator.generate("medium")

    assert solver.solve(board) is True
    assert board.is_complete()

    # Check every row.
    for row in range(9):
        values = [board.get(row, col) for col in range(9)]
        assert sorted(values) == list(range(1, 10))

    # Check every column.
    for col in range(9):
        values = [board.get(row, col) for row in range(9)]
        assert sorted(values) == list(range(1, 10))

    # Check every 3x3 box.
    for box_row in range(0, 9, 3):
        for box_col in range(0, 9, 3):
            values = []

            for row in range(box_row, box_row + 3):
                for col in range(box_col, box_col + 3):
                    values.append(board.get(row, col))

            assert sorted(values) == list(range(1, 10))