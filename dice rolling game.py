import random

def roll_dice():
    return random.randint(1,6)

print("Welcome to the dice rolling game!")
while True:
    input("Please enter to roll the dice")
    dice = roll_dice()
    print(f"You rolled a {dice}!")
    
    choice = input("Do you wnat to roll the dice again?(yes/no)").lower()
    if choice!= "yes":
        print("Thank You for playing the game!")
        break 