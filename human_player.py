
from player import Player
from game import Game


class Human(Player):

    def __init__(self, game: Game | None = None):
        super().__init__()
        self.game = game if game is not None else Game()
        self.verbose = True

    def calculate_next_guess(self):
        while True:
            self.print_game()
            next_guess = []
            while len(next_guess) < self.game.row_length:
                print("Your current guess:", next_guess)
                color = input(
                    "Color? (\"RESTART\" to restart, \"SOL\" for solution)").upper()
                if color in self.game.possible_colors:
                    next_guess.append(color)
                elif color.lower() == "restart":
                    next_guess = []
                elif color.lower() == "sol":
                    print(self.game.solution)

            print("Your current guess:", next_guess)
            ready = input("Send it? (enter for yes)")
            if not ready:  # Meaning ready (naturally...)
                return next_guess
            else:
                print("Didn't play.")


def main():
    p1 = Human()
    p1.game_loop()


if __name__ == "__main__":
    main()
