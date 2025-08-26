# Add another situations like:
# level of game (hard (guess 3 times), medium (6 times), easy (10 times)
# assume that you have 100$, each game you spent 5$. Play game until you choose stop, report the game you win/lost and amount you have.
import random
if __name__ == "__main__":
    money = 100
    wins = 0
    loses = 0
    print("Welcome to the game!")

    while money >= 5:
        level = input("Which level of game do you want to play? Easy(e), Medium(m), Hard(h): ")
        if level == "h":
            attemps = 3
        elif level == "e":
            attemps = 10
        elif level == "m":
            attemps = 6

        money -= 5
        computer = random.randint(1, 100)
        print("Computer thinks a number between 1 and 100")

        for i in range(1, attemps + 1):
            try:
                guess = int(input("Guess a number between 1 and 100: "))
            except ValueError:
                print("You didn't enter a number. Try again.")
                continue

            if guess > computer:
                print("You guessed too high. Try again.")
            elif guess < computer:
                print("You guessed too low. Try again.")
            else:
                wins += 1
                print("You won!")
                break

        else:
            print("You loose!")
            loses += 1
        print(f"money left: {money}")

        if money < 5:
            print("give us more money to play!")
            break

        play_again = input("Would you like to play again? (Y/N): ").strip().lower()
        if play_again != "y":
            break




