
from player import Player
import random

class Random(Player):

    def __init__(self):
        super().__init__()

        # Attribute verbose decides whether to print games
        self.verbose = True

    def calculate_next_guess(self):

        # List of Row objects.
        # Each Row has attributes "colors" and "result"
        # colors: tuple of guessed colors
        # result: dictionary with "white" and "black" for that particular row
        board = self.game.rows

        # List of all possible colors (moves)
        possible_colors = self.game.possible_colors

        # Integer, length of every row in the game
        row_length = self.game.row_length

        return random.choices(possible_colors, k=row_length)


def main():
    p1 = Random()
    p1.game_loop()


if __name__ == "__main__":
    main()
