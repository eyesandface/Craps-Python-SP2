import random

def roll_dice():
    first = random.randint(1, 6)
    second = random.randint(1, 6)
    total = first + second
    print(f"You rolled {first} and {second}. The sum is {total}")
    return total


def craps():
    print("Welcome to the game!\nPlease, roll the dice.")
    first_roll = roll_dice()

    if first_roll == 7 or first_roll == 11:
        print("You win:)")
    elif first_roll in [2, 3, 12]:
        print("You lost:(")
    elif first_roll in [4, 5, 6, 8, 9, 10]:
        goal = first_roll
        print(f"Your goal is {goal}.")
        while True:
            new_roll = roll_dice()
            if new_roll == goal:
                print("You win:)")
                break
            elif new_roll == 7:
                print("You lost:(")
                break
    return


craps() 