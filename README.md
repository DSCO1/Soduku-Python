```markdown
# Sudoku - Python Developer Technical Assessment

A desktop-based Sudoku application developed in Python using Tkinter.

The application allows users to generate Sudoku puzzles with different difficulty levels, enter solutions, receive hints, validate answers, track mistakes, and monitor solving time.

---

## Features

- Generate Sudoku puzzles dynamically
- Three difficulty levels:
  - Easy
  - Medium
  - Hard
- Interactive 9×9 Sudoku board
- Automatic validation of user input
- Prevents invalid Sudoku moves
- Prevents incorrect solution values from being entered
- Mistake counter
- Timer
- Hint functionality
- Reset current puzzle
- Start a new puzzle
- Check puzzle completion
- Automatic completion detection
- Clear distinction between fixed puzzle values and user-entered values
- Visual separation of 3×3 Sudoku boxes
- Keyboard-friendly cell input
- Handles Backspace, Delete, and arrow-key navigation
- Automated test suite using Pytest

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11+ | Core programming language |
| Tkinter | Desktop graphical user interface |
| Pytest | Automated testing |

The application uses Python's standard library for the Sudoku logic and Tkinter-based interface.

---

## Project Structure

```text
Sudoku-Python-Assessment/
│
├── main.py
│
├── sudoku/
│   ├── __init__.py
│   ├── board.py
│   ├── solver.py
│   └── generator.py
│
├── ui/
│   ├── __init__.py
│   └── app.py
│
├── tests/
│   └── test_sudoku.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

---

## Module Overview

### `main.py`

Application entry point.

It initializes the Tkinter root window and starts the Sudoku application.

### `sudoku/board.py`

Contains the `SudokuBoard` class and core board operations, including:

- Reading and updating cells
- Checking whether cells are empty
- Checking fixed cells
- Validating Sudoku moves
- Finding empty cells
- Checking whether the board is complete
- Resetting the puzzle
- Creating independent board copies

### `sudoku/solver.py`

Contains the `SudokuSolver` class.

The solver uses a recursive backtracking approach to find a valid solution for a Sudoku board.

### `sudoku/generator.py`

Contains the `SudokuGenerator` class.

It is responsible for:

- Generating a complete valid Sudoku grid
- Randomizing candidate numbers
- Removing cells according to the selected difficulty
- Returning the generated puzzle as a `SudokuBoard`

### `ui/app.py`

Contains the Tkinter graphical interface and game controls.

It manages:

- Sudoku grid
- Difficulty selection
- User input
- Timer
- Mistake counter
- Hints
- Reset
- New Game
- Solution checking
- Status messages
- Fixed and editable cells
- Puzzle completion

### `tests/test_sudoku.py`

Contains automated tests covering:

- Sudoku board behavior
- Cell validation
- Row constraints
- Column constraints
- 3×3 box constraints
- Solver functionality
- Puzzle generation
- Generated puzzle validity
- Complete solution validity
- Difficulty validation

---

## Requirements

- Python 3.11 or later
- Tkinter
- Pytest

Tkinter is included with standard Python installations on Windows.

---

## Installation

### 1. Clone or Extract the Project

Open a terminal in the project directory:

```bash
cd Sudoku-Python-Assessment
```

### 2. Create a Virtual Environment

On Windows:

```bash
python -m venv .venv
```

Activate the environment:

```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

---

## Running the Application

Run:

```bash
python main.py
```

The Sudoku desktop application will open in a Tkinter window.

---

## How to Play

### 1. Select Difficulty

Choose one of:

```text
Easy
Medium
Hard
```

Click **New Game** to generate a puzzle using the selected difficulty.

### 2. Enter a Number

Select an empty cell and enter a number from `1` to `9`.

The application checks:

1. Whether the input is valid.
2. Whether the move follows Sudoku rules.
3. Whether the entered number matches the generated solution.

Invalid or incorrect values are rejected and increase the mistake counter.

Fixed puzzle cells cannot be modified.

### 3. Use Hint

Click **Hint** to reveal the correct value for an available empty cell.

The application displays the hint through the status area.

### 4. Reset

Click **Reset** to restore the current puzzle to its original state.

This removes user-entered values and resets the current game state.

### 5. Check

Click **Check** to verify whether the puzzle has been completed correctly.

If the puzzle is correctly completed, the application displays a completion message.

### 6. New Game

Click **New Game** to generate a new puzzle using the currently selected difficulty.

---

## Sudoku Rules

A valid Sudoku solution must satisfy the following rules:

- Each row must contain the numbers `1` through `9` without repetition.
- Each column must contain the numbers `1` through `9` without repetition.
- Each 3×3 box must contain the numbers `1` through `9` without repetition.

The application validates these constraints when users enter values.

---

## Difficulty Levels

The puzzle generator supports three difficulty levels:

| Difficulty | Cells Removed |
|---|---:|
| Easy | 35 |
| Medium | 45 |
| Hard | 55 |

The number of removed cells is configured in `sudoku/generator.py`.

> **Note:** Difficulty is currently based on the number of cells removed from a completed Sudoku grid. It is not based on a formal Sudoku solving-complexity rating.

---

## Sudoku Solving Algorithm

The application uses a **backtracking algorithm** to solve Sudoku puzzles.

The general process is:

```text
Find an empty cell
       │
       ▼
Try numbers from 1 to 9
       │
       ▼
Is the number valid?
       │
       ├── No ──► Try next number
       │
       └── Yes
             │
             ▼
       Place the number
             │
             ▼
       Solve remaining cells
             │
       ┌─────┴─────┐
       │           │
    Success      Failure
       │           │
       ▼           ▼
     Return     Backtrack
      True          │
                    ▼
              Try next number
```

If a selected number eventually leads to a dead end, the solver removes that number and tries another candidate.

This continues until the puzzle is solved or no valid solution exists.

---

## Puzzle Generation

Puzzle generation follows these steps:

```text
Create an empty 9×9 board
          │
          ▼
Generate a complete valid Sudoku
          │
          ▼
Randomize candidate numbers
          │
          ▼
Remove cells according to difficulty
          │
          ▼
Return Sudoku puzzle
```

The generated puzzle maintains valid row, column, and 3×3 box constraints.

---

## Validation Flow

When a user enters a number, the application follows this process:

```text
User enters number
       │
       ▼
Is the input 1-9?
       │
       ▼
Does it follow Sudoku rules?
       │
       ▼
Does it match the solution?
       │
   ┌───┴───┐
   │       │
  Yes      No
   │       │
   ▼       ▼
 Accept   Reject
   │       │
   ▼       ▼
Update   Increase
board    mistake count
```

This prevents a user from entering a number that is either invalid according to Sudoku rules or inconsistent with the generated solution.

---

## Application Architecture

The application follows a separation-of-responsibilities approach:

```text
                       main.py
                          │
                          ▼
                     SudokuApp
                          │
             ┌────────────┼────────────┐
             │            │            │
             ▼            ▼            ▼
           Board        Solver      Generator
             │            │            │
             └────────────┼────────────┘
                          │
                          ▼
                    Sudoku Puzzle
```

### Board

Responsible for maintaining the current game state and enforcing Sudoku board rules.

### Solver

Responsible for finding a complete valid solution using backtracking.

### Generator

Responsible for creating Sudoku puzzles according to the selected difficulty.

### UI

Responsible for interaction between the user and the Sudoku engine.

---

## Testing

The project includes an automated test suite using Pytest.

Run all tests with:

```bash
python -m pytest
```

The current test suite contains **28 tests**.

Expected result:

```text
28 passed
```

The tests cover areas including:

- Board creation
- Cell access
- Empty-cell detection
- Fixed-cell detection
- Valid moves
- Invalid row moves
- Invalid column moves
- Board reset
- Solver functionality
- Solver preservation of original cells
- Puzzle generation
- Difficulty validation
- Generated puzzle structure
- Generated puzzle constraints
- Generated puzzle solvability
- Complete Sudoku solution validation
- Row validation
- Column validation
- 3×3 box validation

### Example Test

The test suite verifies that a generated puzzle can be solved:

```python
generator = SudokuGenerator()
solver = SudokuSolver()

board = generator.generate("medium")

assert solver.solve(board) is True
assert board.is_complete()
```

The tests also verify that a completed Sudoku contains every number from `1` to `9` exactly once in every row, column, and 3×3 box.

---

## Input Handling

The application supports common keyboard interactions for Sudoku cells.

Supported interactions include:

- Number input (`1`–`9`)
- Backspace
- Delete
- Arrow-key navigation
- Empty-cell editing
- Fixed-cell protection

Invalid input is handled without allowing invalid values to corrupt the board state.

---

## Design Considerations

### Separation of Concerns

The Sudoku logic is separated from the graphical user interface.

This allows the board, solver, and generator to be tested independently of Tkinter.

### Reusable Solver

The solver operates independently of the UI.

This makes it possible to test Sudoku-solving functionality directly without launching the graphical application.

### Automated Testing

Core Sudoku functionality is covered by automated tests to reduce the risk of regressions when modifying the application.

### Input Validation

The UI validates user input before modifying the board and prevents invalid Sudoku states.

### Original Puzzle Preservation

`SudokuBoard` maintains the original puzzle separately from the current game state.

This allows the application to:

- Identify fixed cells
- Prevent modification of original puzzle values
- Reset the current puzzle

---

## Future Improvements

Possible future enhancements include:

- Sudoku difficulty calibration based on actual solving complexity
- Multiple hint levels
- Candidate number display
- Pause/resume timer
- Puzzle statistics
- Score calculation
- Improved accessibility
- Additional automated UI tests
- Save and resume game functionality
- Improved puzzle generation with uniqueness verification

---

## Author

**Ujjawal Shrivastava**

Python Developer Technical Assessment
```