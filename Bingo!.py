import random


class BingoGame:
    player_list = []

    def __init__(self):
        self.name = input("Enter your name: ").strip()
        self.__random_number = random.randint(1, 10)
        self.__guesses_left = 3
        self.__win_state = False

        BingoGame.player_list.append(self)

    def check_answer(self):
        print(f"\n--- {self.name}'s Turn ---")
        print(f"Guesses left: {self.__guesses_left}")

        while True:
            try:
                answer = int(input("Enter your guess (1-10): "))

                if 1 <= answer <= 10:
                    break

                print("Please enter a number between 1 and 10.")

            except ValueError:
                print("Please enter a valid number.")

        if answer > self.__random_number:
            print("Too high! Try a lower number.")
        elif answer < self.__random_number:
            print("Too low! Try a higher number.")
        else:
            print("\n🎉 Bingo!")
            print(f"{self.name} is the winner!")
            self.__win_state = True
            return

        self.__guesses_left -= 1

        if self.__guesses_left > 0:
            print(f"You have {self.__guesses_left} guesses left.")
        else:
            print("No guesses left!")

    def has_guess_left(self):
        return self.__guesses_left > 0

    def has_won(self):
        return self.__win_state

    @classmethod
    def game_has_winner(cls):
        return any(player.has_won() for player in cls.player_list)


class GameController:
    def __init__(self):
        print("\n" + "=" * 35)
        print("         🎯 BINGO GAME")
        print("=" * 35)

        while True:
            active_players = [
                player for player in BingoGame.player_list
                if player.has_guess_left() and not player.has_won()
            ]

            if BingoGame.game_has_winner() or not active_players:
                break

            for player in active_players:
                player.check_answer()

                if BingoGame.game_has_winner():
                    break

        print("\n" + "=" * 35)

        if BingoGame.game_has_winner():
            print("🏆 GAME OVER!")
        else:
            print("GAME OVER! No one won.")

        print("=" * 35)


def show_menu():
    print("\n" + "=" * 35)
    print("         🎯 BINGO GAME")
    print("=" * 35)
    print("1. Add Player")
    print("2. Start Game")
    print("3. Exit")
    print("=" * 35)


if __name__ == "__main__":

    while True:
        show_menu()

        choice = input("Choose an option: ").strip()

        if choice == "1":
            BingoGame()
            print(f"Player '{BingoGame.player_list[-1].name}' added successfully!")

        elif choice == "2":
            if BingoGame.player_list:
                print(f"\nPlayers: {len(BingoGame.player_list)}")
                GameController()
            else:
                print("\nPlease add at least one player first.")

        elif choice == "3":
            print("\nThanks for playing! 👋")
            break

        else:
            print("\nInvalid option. Please choose 1, 2, or 3.")