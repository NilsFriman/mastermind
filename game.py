
import random


class Row:

    def __init__(self, colors: tuple, result: dict):
        self.colors = colors
        self.result = result


class Game:

    def __init__(self, solution: tuple | None = None,
                 rows: list | None = None,
                 possible_colors: tuple | None = None,
                 row_length: int | None = None):

        self.possible_colors = possible_colors if possible_colors is not None else (
            "BLU",
            "RED",
            "GRE",
            "WHI",
            "YEL",
            "BRO",
            "BLA",
            "ORA"
        )
        self.row_length = row_length if row_length is not None else 4

        self._solution = solution if solution is not None else self.random_solution()
        self.rows = list(rows) if rows is not None else []

        self.over = False

    def copy(self):
        # TODO: Hantera bättre
        if self.over:
            raise ValueError(
                "Error: Should never copy game when game is over.")

        return Game(self._solution, self.rows, self.possible_colors, self.row_length)

    def add_row(self, row: Row):
        self.rows.append(row)

    def play_colors(self, colors):
        if len(colors) != self.row_length:
            raise ValueError(f"Error: Must guess {self.row_length} colors.")
        if self.over:
            raise ValueError("Error: The game is already over.")
        result = self.calculate_result(colors, self._solution)
        if result["black"] == self.row_length:
            self.over = True
        self.add_row(Row(tuple(colors), result))
        return result

    @staticmethod
    def calculate_result(guess, solution):

        cc_guess = list(guess)
        cc_solution = list(solution)

        result = {
            "black": 0,
            "white": 0
        }

        for i in range(len(cc_solution)):
            if cc_solution[i] == cc_guess[i] and cc_guess[i] is not None:
                result["black"] += 1
                cc_guess[i] = None
                cc_solution[i] = None

        for color_guess in cc_guess:
            if color_guess is not None and color_guess in cc_solution:
                result["white"] += 1
                cc_solution[cc_solution.index(color_guess)] = None

        return result

    def random_solution(self):
        return tuple(random.choices(self.possible_colors, k=self.row_length))

    def __str__(self):
        s = "BOARD:\n"
        for row in self.rows:
            s += f"{row.colors}  |  {row.result}\n"
        return s
