import random
def dice_roll():
    while True:
        roll_result = random.randint(1, 6)

        roll = input("press Enter to roll the dice: or 'q' to quit: ")

        if roll.lower() == "q":
            print("Goodbye!")
            break

        elif roll == "":
            print(f"You rolled: {roll_result}")

        else:
            print("Invalid input, Press Enter or 'q'.")

dice_roll()