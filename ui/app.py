import tkinter as tk

from sudoku.generator import SudokuGenerator
from sudoku.solver import SudokuSolver


class SudokuApp:
    """Main Tkinter application for the Sudoku game."""

    # =========================================================
    # UI CONFIGURATION
    # =========================================================

    WINDOW_BG = "#F4F6F8"
    BOARD_BG = "#FFFFFF"

    FIXED_BG = "#E5E7EB"
    USER_BG = "#FFFFFF"

    FIXED_TEXT = "#111827"
    USER_TEXT = "#2563EB"

    CELL_BORDER = "#9CA3AF"
    BOX_BORDER = "#374151"

    BUTTON_BG = "#2563EB"
    BUTTON_ACTIVE = "#1D4ED8"
    BUTTON_TEXT = "#FFFFFF"

    STATUS_BG = "#E5E7EB"
    STATUS_TEXT = "#374151"

    def __init__(self, root):
        self.root = root

        self.root.title("Sudoku")
        self.root.configure(
            bg=self.WINDOW_BG
        )
        self.root.resizable(
            False,
            False
        )

        # Sudoku components.
        self.generator = SudokuGenerator()
        self.solver = SudokuSolver()

        # Current puzzle and its solution.
        self.board = None
        self.solution_board = None

        # UI cells.
        self.cells = []

        # Game state.
        self.mistakes = 0
        self.timer_seconds = 0
        self.timer_running = False

        # Difficulty selector.
        self.difficulty = tk.StringVar(
            value="Medium"
        )

        self._create_widgets()

        # Start first game.
        self._start_new_game()

        # Start timer loop.
        self._update_timer()

    # =========================================================
    # UI CREATION
    # =========================================================

    def _create_widgets(self):
        """Create all application widgets."""

        main_frame = tk.Frame(
            self.root,
            bg=self.WINDOW_BG,
            padx=20,
            pady=15,
        )
        main_frame.pack()

        # -----------------------------------------------------
        # TITLE
        # -----------------------------------------------------

        title = tk.Label(
            main_frame,
            text="Sudoku",
            font=("Arial", 28, "bold"),
            bg=self.WINDOW_BG,
            fg="#111827",
        )
        title.pack()

        subtitle = tk.Label(
            main_frame,
            text="Test your logic and solve the puzzle!",
            font=("Arial", 10),
            bg=self.WINDOW_BG,
            fg="#6B7280",
        )
        subtitle.pack(
            pady=(2, 12)
        )

        # -----------------------------------------------------
        # DIFFICULTY
        # -----------------------------------------------------

        difficulty_frame = tk.Frame(
            main_frame,
            bg=self.WINDOW_BG,
        )
        difficulty_frame.pack(
            pady=(0, 12)
        )

        difficulty_label = tk.Label(
            difficulty_frame,
            text="Difficulty:",
            font=("Arial", 11, "bold"),
            bg=self.WINDOW_BG,
            fg="#374151",
        )
        difficulty_label.pack(
            side=tk.LEFT,
            padx=(0, 7),
        )

        difficulty_menu = tk.OptionMenu(
            difficulty_frame,
            self.difficulty,
            "Easy",
            "Medium",
            "Hard",
        )

        difficulty_menu.config(
            font=("Arial", 10),
            width=8,
            bg="#FFFFFF",
            fg="#111827",
            activebackground="#E5E7EB",
            activeforeground="#111827",
            relief=tk.GROOVE,
            bd=1,
        )

        difficulty_menu["menu"].config(
            font=("Arial", 10)
        )

        difficulty_menu.pack(
            side=tk.LEFT
        )

        # -----------------------------------------------------
        # SUDOKU BOARD
        # -----------------------------------------------------

        # Outer dark border around the complete board.
        board_outer = tk.Frame(
            main_frame,
            bg=self.BOX_BORDER,
            padx=3,
            pady=3,
        )
        board_outer.pack()

        board_frame = tk.Frame(
            board_outer,
            bg=self.BOARD_BG,
        )
        board_frame.pack()

        for row in range(9):

            row_cells = []

            for col in range(9):

                # -------------------------------------------------
                # CELL FRAME
                # -------------------------------------------------
                #
                # Every cell gets its own border.
                # Additional spacing is added after every
                # third row/column to visually separate
                # the 3x3 Sudoku boxes.
                # -------------------------------------------------

                cell_frame = tk.Frame(
                    board_frame,
                    bg=self.CELL_BORDER,
                    padx=1,
                    pady=1,
                )

                left_pad = (
                    2 if col % 3 == 0 else 0
                )

                top_pad = (
                    2 if row % 3 == 0 else 0
                )

                right_pad = (
                    3 if col % 3 == 2 else 0
                )

                bottom_pad = (
                    3 if row % 3 == 2 else 0
                )

                cell_frame.grid(
                    row=row,
                    column=col,
                    padx=(
                        left_pad,
                        right_pad,
                    ),
                    pady=(
                        top_pad,
                        bottom_pad,
                    ),
                )

                # -------------------------------------------------
                # ENTRY
                # -------------------------------------------------

                cell = tk.Entry(
                    cell_frame,
                    width=2,
                    font=("Arial", 20, "bold"),
                    justify="center",
                    relief=tk.FLAT,
                    bd=0,
                    highlightthickness=0,
                    bg=self.USER_BG,
                    fg=self.USER_TEXT,
                    insertbackground=self.USER_TEXT,
                )

                cell.pack(
                    ipadx=5,
                    ipady=5,
                )

                # Handle keyboard input.
                cell.bind(
                    "<KeyPress>",
                    lambda event, r=row, c=col:
                    self._handle_cell_input(
                        event,
                        r,
                        c,
                    ),
                )

                row_cells.append(cell)

            self.cells.append(row_cells)

        # -----------------------------------------------------
        # GAME INFORMATION
        # -----------------------------------------------------

        info_frame = tk.Frame(
            main_frame,
            bg=self.WINDOW_BG,
        )
        info_frame.pack(
            pady=(12, 5)
        )

        self.timer_label = tk.Label(
            info_frame,
            text="Time: 00:00",
            font=("Arial", 11, "bold"),
            bg=self.WINDOW_BG,
            fg="#374151",
        )

        self.timer_label.pack(
            side=tk.LEFT,
            padx=20,
        )

        self.mistakes_label = tk.Label(
            info_frame,
            text="Mistakes: 0",
            font=("Arial", 11, "bold"),
            bg=self.WINDOW_BG,
            fg="#374151",
        )

        self.mistakes_label.pack(
            side=tk.LEFT,
            padx=20,
        )

        # -----------------------------------------------------
        # STATUS MESSAGE
        # -----------------------------------------------------

        status_frame = tk.Frame(
            main_frame,
            bg=self.STATUS_BG,
            padx=10,
            pady=7,
        )

        status_frame.pack(
            fill=tk.X,
            pady=(5, 12),
        )

        self.status_label = tk.Label(
            status_frame,
            text="",
            font=("Arial", 10),
            bg=self.STATUS_BG,
            fg=self.STATUS_TEXT,
            wraplength=400,
        )

        self.status_label.pack()

        # -----------------------------------------------------
        # CONTROL BUTTONS
        # -----------------------------------------------------

        button_frame = tk.Frame(
            main_frame,
            bg=self.WINDOW_BG,
        )
        button_frame.pack(
            pady=(0, 5)
        )

        self._create_button(
            button_frame,
            "New Game",
            self._start_new_game,
            0,
        )

        self._create_button(
            button_frame,
            "Check",
            self._check_solution,
            1,
        )

        self._create_button(
            button_frame,
            "Hint",
            self._give_hint,
            2,
        )

        self._create_button(
            button_frame,
            "Reset",
            self._reset_game,
            3,
        )

    def _create_button(
        self,
        parent,
        text,
        command,
        column,
    ):
        """Create a consistently styled button."""

        button = tk.Button(
            parent,
            text=text,
            command=command,
            width=11,
            font=("Arial", 10, "bold"),
            bg=self.BUTTON_BG,
            fg=self.BUTTON_TEXT,
            activebackground=self.BUTTON_ACTIVE,
            activeforeground=self.BUTTON_TEXT,
            relief=tk.FLAT,
            bd=0,
            cursor="hand2",
        )

        button.grid(
            row=0,
            column=column,
            padx=4,
        )

    # =========================================================
    # NEW GAME
    # =========================================================

    def _start_new_game(self):
        """Generate and display a new Sudoku puzzle."""

        difficulty = self.difficulty.get().lower()

        # Generate puzzle.
        self.board = self.generator.generate(
            difficulty
        )

        # Create independent copy for solution.
        self.solution_board = self.board.copy()

        # Solve the copy.
        solved = self.solver.solve(
            self.solution_board
        )

        if not solved:
            raise RuntimeError(
                "Failed to generate a solvable Sudoku puzzle."
            )

        # Reset game state.
        self.mistakes = 0
        self.timer_seconds = 0
        self.timer_running = True

        # Display puzzle.
        self._display_board()

        self._update_game_info()

        self.status_label.config(
            text=(
                f"{self.difficulty.get()} "
                "puzzle started. Good luck!"
            )
        )

    # =========================================================
    # DISPLAY BOARD
    # =========================================================

    def _display_board(self):
        """Display the current Sudoku board."""

        for row in range(9):

            for col in range(9):

                cell = self.cells[row][col]

                # Reset cell appearance.
                cell.config(
                    state="normal",
                    bg=self.USER_BG,
                    fg=self.USER_TEXT,
                )

                cell.delete(
                    0,
                    tk.END,
                )

                value = self.board.get(
                    row,
                    col,
                )

                # -------------------------------------------------
                # FIXED PUZZLE CELL
                # -------------------------------------------------

                if value != 0:

                    cell.insert(
                        0,
                        str(value),
                    )

                    cell.config(
                        state="readonly",
                        readonlybackground=self.FIXED_BG,
                        fg=self.FIXED_TEXT,
                    )

    # =========================================================
    # INPUT HANDLING
    # =========================================================

    def _handle_cell_input(
        self,
        event,
        row,
        col,
    ):
        """
        Handle keyboard input for a Sudoku cell.

        Only digits 1-9 are accepted.
        Invalid Sudoku moves are rejected.
        Wrong-but-locally-valid answers are also rejected.
        """

        # -----------------------------------------------------
        # FIXED CELLS
        # -----------------------------------------------------

        if self.board.is_fixed(
            row,
            col,
        ):
            return "break"

        cell = self.cells[row][col]

        # -----------------------------------------------------
        # CLEAR CELL
        # -----------------------------------------------------

        if event.keysym in (
            "BackSpace",
            "Delete",
        ):

            cell.delete(
                0,
                tk.END,
            )

            self.board.set(
                row,
                col,
                0,
            )

            self.status_label.config(
                text="Cell cleared."
            )

            return "break"

        # -----------------------------------------------------
        # IGNORE SPECIAL KEYS
        # -----------------------------------------------------
        #
        # Arrow keys, Shift, Ctrl, Tab, etc. don't have
        # a useful event.char value.
        #
        # This prevents:
        #
        # ValueError: invalid literal for int()
        #
        # -----------------------------------------------------

        if not event.char:

            return "break"

        # -----------------------------------------------------
        # ONLY ALLOW 1-9
        # -----------------------------------------------------

        if event.char not in "123456789":

            self.status_label.config(
                text=(
                    "Please enter a number "
                    "from 1 to 9."
                )
            )

            return "break"

        value = int(event.char)

        # -----------------------------------------------------
        # SUDOKU RULE VALIDATION
        # -----------------------------------------------------

        if not self.board.is_valid_move(
            row,
            col,
            value,
        ):

            self.mistakes += 1

            self._update_game_info()

            self.status_label.config(
                text=(
                    f"{value} cannot be placed at "
                    f"row {row + 1}, "
                    f"column {col + 1}."
                )
            )

            return "break"

        # -----------------------------------------------------
        # CHECK ACTUAL SOLUTION
        # -----------------------------------------------------

        correct_value = (
            self.solution_board.get(
                row,
                col,
            )
        )

        if value != correct_value:

            self.mistakes += 1

            self._update_game_info()

            self.status_label.config(
                text=(
                    f"{value} is not the correct value "
                    f"for row {row + 1}, "
                    f"column {col + 1}."
                )
            )

            return "break"

        # -----------------------------------------------------
        # CORRECT ANSWER
        # -----------------------------------------------------

        # Clear first so the cell never contains
        # multiple characters.
        cell.delete(
            0,
            tk.END,
        )

        cell.insert(
            0,
            str(value),
        )

        cell.config(
            fg=self.USER_TEXT,
        )

        self.board.set(
            row,
            col,
            value,
        )

        self.status_label.config(
            text=(
                f"Correct! {value} "
                "is the right value."
            )
        )

        # -----------------------------------------------------
        # AUTOMATIC COMPLETION
        # -----------------------------------------------------

        if self.board.is_complete():

            self._check_solution()

        return "break"

    # =========================================================
    # RESET
    # =========================================================

    def _reset_game(self):
        """Reset the current puzzle."""

        self.board.reset()

        self.mistakes = 0
        self.timer_seconds = 0
        self.timer_running = True

        self._display_board()
        self._update_game_info()

        self.status_label.config(
            text="Puzzle reset."
        )

    # =========================================================
    # CHECK SOLUTION
    # =========================================================

    def _check_solution(self):
        """Check whether the current puzzle is solved."""

        # -----------------------------------------------------
        # INCOMPLETE BOARD
        # -----------------------------------------------------

        if not self.board.is_complete():

            self.status_label.config(
                text=(
                    "The puzzle is not "
                    "complete yet."
                )
            )

            return

        # -----------------------------------------------------
        # COMPARE AGAINST SOLUTION
        # -----------------------------------------------------

        for row in range(9):

            for col in range(9):

                current_value = (
                    self.board.get(
                        row,
                        col,
                    )
                )

                correct_value = (
                    self.solution_board.get(
                        row,
                        col,
                    )
                )

                if current_value != correct_value:

                    self.status_label.config(
                        text=(
                            "Some entries "
                            "are incorrect."
                        )
                    )

                    return

        # -----------------------------------------------------
        # SOLVED
        # -----------------------------------------------------

        self.timer_running = False

        self.status_label.config(
            text=(
                "Congratulations! "
                "You solved the puzzle "
                f"in {self._format_time()}."
            )
        )

    # =========================================================
    # HINT
    # =========================================================

    def _give_hint(self):
        """Reveal the correct value for one empty cell."""

        for row in range(9):

            for col in range(9):

                if self.board.is_empty(
                    row,
                    col,
                ):

                    correct_value = (
                        self.solution_board.get(
                            row,
                            col,
                        )
                    )

                    cell = self.cells[row][col]

                    cell.delete(
                        0,
                        tk.END,
                    )

                    cell.insert(
                        0,
                        str(correct_value),
                    )

                    cell.config(
                        fg=self.USER_TEXT,
                    )

                    self.board.set(
                        row,
                        col,
                        correct_value,
                    )

                    self.status_label.config(
                        text=(
                            f"Hint: Row {row + 1}, "
                            f"Column {col + 1} = "
                            f"{correct_value}"
                        )
                    )

                    # If this hint completed the puzzle,
                    # automatically finish the game.
                    if self.board.is_complete():

                        self._check_solution()

                    return

        self.status_label.config(
            text=(
                "No empty cells available "
                "for a hint."
            )
        )

    # =========================================================
    # GAME INFORMATION
    # =========================================================

    def _update_game_info(self):
        """Update timer and mistake information."""

        self.mistakes_label.config(
            text=f"Mistakes: {self.mistakes}"
        )

        self.timer_label.config(
            text=(
                f"Time: {self._format_time()}"
            )
        )

    # =========================================================
    # TIMER
    # =========================================================

    def _format_time(self):
        """Return elapsed time as MM:SS."""

        minutes = self.timer_seconds // 60
        seconds = self.timer_seconds % 60

        return f"{minutes:02d}:{seconds:02d}"

    def _update_timer(self):
        """Update the timer every second."""

        if self.timer_running:

            self.timer_seconds += 1

            self.timer_label.config(
                text=(
                    f"Time: {self._format_time()}"
                )
            )

        self.root.after(
            1000,
            self._update_timer,
        )