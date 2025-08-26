# 2.Write a game that simulate rolling a pair of dice.
# -If the sum of two faces is greater than 5 à “Tài”
# -Otherwise  à “Xỉu”
# -User ask for guessing “Tài” or “Xỉu”
# -Match the results
# -After one turn, ask user for continue playing game.
# -**** Extend the game by asking the user to enter an amount of money, then continue playing until the user runs out of money or the user stops playing. Statistics of results.
import random

def roll_dice():
    dice_1 = random.randint(1, 6)
    dice_2 = random.randint(1, 6)
    return dice_1 + dice_2

if __name__ == "__main__":

    money = int(input("How much money would you like to play?"))
    wins = 0
    loses = 0

    while money > 0:
        print("You rolled a " + str(money))

        try:
            bet = int(input("How much money would you like to bet?"))
            if bet > money:
                print("out of money")
                continue
            if bet < 0:
                print("bet must be greater than 0")
                continue
        except ValueError:
            print("You didn't enter a number")
            continue

        guess = input("Guess 'Tai' or 'Xiu': ").strip().lower()
        if guess not in ("tai", "xiu"):
            print("Invalid input")
            continue

        total = roll_dice()
        result = 'tai' if total > 5 else 'xiu'

        print(f"You rolled a {total} -> {result}")

        if guess == "tai" and result == "tai":
            print("You win!")
            wins += 1
            money += bet
        elif guess == "xiu" and result == "xiu":
            print("You win!")
            money += bet
            wins += 1
        else:
            print("You lose")
            loses += 1
            money -= bet

        if money <= 0:
            print("no money")
            break

        play_again = input("Do you want to play again? (y/n): ").strip().lower()
        if play_again != "y":
            print("Thank you for playing")
            break

