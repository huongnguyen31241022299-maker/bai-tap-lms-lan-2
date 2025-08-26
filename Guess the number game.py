# 1. Guess The Number Game:
# -we will generate a random number with the help of randint() function from 1 to 100 and ask the user to guess it.
# -After every guess, the user will be told if the number is above or below the randomly generated number.
# -The user will win if they guess the number maximum five attempts.
# -Ask the user to stop or continue playing again.
import random

if __name__ == '__main__':
    while True:
        print("computer thinks a number between 1 and 100")
        computer = random.randint(1, 100)
        print(computer)
        attemps = 5
        for i in range(1, attemps + 1):
            try:
                guess = int(input("Guess the number between 1 and 100: "))
            except ValueError:
                print("Sorry, that's not a number. Try again.")
                continue
            if guess > computer:
                print("You guessed too high")
            elif guess < computer:
                print("You guessed too low")
            else:
                print("You win")
                break

            if i == attemps:
                print("You loose")
        play_again = input("Do you want to play again? (y/n): ").strip().lower()
        if play_again != "y":
            print("Thank you for playing")
            break




# ***
# Add another situations like:
# level of game (hard (guess 3 times), medium (6 times), easy (10 times)
# assume that you have 100$, each game you spent 5$. Play game until you choose stop, report the game you win/lost and amount you have.

#
