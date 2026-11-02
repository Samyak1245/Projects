import random

p1 = random.choice([-1, 0, 1])
p2 = input("Enter your choice: ")
dict = {"r": -1, "p": 0, "s": 1}
dict2 = {-1: "rock", 0: "Paper", 1: "Scissors"}

p2 = dict[p2]

print(f"Computer chose {dict2[p1]}\nYou chose {dict2[p2]}")

if p1 == p2:
    print("It's a tie!")

else:
    if (
        (p1 == -1 and p2 == 1)
        or (p1 == 0 and p2 == -1)
        or (p1 == 1 and p2 == 0)
    ):
        print("Computer wins!")
    else:
        print("You win!")

