import random

# Computer randomly choose karega: 1 for Snake, -1 for Water, 0 for Gun
computer = random.choice([1, -1, 0])

# User se input string me lenge (int me convert nahi karenge)
youstr = input("Enter your choice (s for Snake, w for Water, g for Gun): ").lower()

yourdict = {"s": 1, "w": -1, "g": 0}
# Reverse dictionary taaki print karate waqt kaam aaye
reverseDict = {1: "Snake", -1: "Water", 0: "Gun"}

# Check karna ki input sahi hai ya nahi
if youstr not in yourdict:
    print("Invalid input! Please choose 's', 'w', or 'g'.")
else:
    you = yourdict[youstr]

    # Batao kisne kya choose kiya
    print(f"\nYou chose: {reverseDict[you]}")
    print(f"Computer chose: {reverseDict[computer]}\n")

    # --- Game Logic ---

    if computer == you:
        print("It's a Draw!")
    else:
        # Snake (1) vs Water (-1) -> Snake wins
        # Water (-1) vs Gun (0) -> Water wins
        # Gun (0) vs Snake (1) -> Gun wins

        if computer == -1 and you == 1:    # Water vs Snake
            print("You Win!")
        elif computer == -1 and you == 0:  # Water vs Gun
            print("You Lose!")

        elif computer == 1 and you == -1:  # Snake vs Water
            print("You Lose!")
        elif computer == 1 and you == 0:   # Snake vs Gun
            print("You Win!")

        elif computer == 0 and you == 1:   # Gun vs Snake
            print("You Lose!")
        elif computer == 0 and you == -1:  # Gun vs Water
            print("You Win!")