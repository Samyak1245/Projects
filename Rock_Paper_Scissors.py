import random

player1 = random.choice([-1, 0, 1])
player2 = input("Enter your choice: ")
dict = {"r": -1, "p": 0, "s": 1}
dict2 = {-1: "rock", 0: "Paper", 1: "Scissors"}

player2 = dict[player2]

print(f"Computer chose {dict2[player1]}\nYou chose {dict2[player2]}")

if player1 == player2:
    print("It's a tie!")

else:
    if (
        (player1 == -1 and player2 == 1)
        or (player1 == 0 and player2 == -1)
        or (player1 == 1 and player2 == 0)
    ):
        print("Computer wins!")
    else:
        print("You win!")

