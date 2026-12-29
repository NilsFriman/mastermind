
from game import Game


class Player:
    def __init__(self, game: Game | None = None, verbose: bool = False):
        self.game = game if game is not None else Game()
        self.verbose = verbose

    def play(self, guess):
        return self.game.play_colors(guess)

    def print_game(self):
        print(self.game)

    def calculate_next_guess(self):
        raise NotImplementedError

    def game_loop(self, max_turns: int = 100):
        for _ in range(max_turns):
            guess = self.calculate_next_guess()
            self.play(guess)
            if self.game.over:
                break

        if self.verbose:
            if self.game.over:
                print("WINNER!")
                self.print_game()
            else:
                print(
                    f"GAME OVER! {max_turns} turns were taken, but the solution wasn't found.")

        return len(self.game.rows)
