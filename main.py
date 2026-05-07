import random

elements = ["rock", "paper", "scissors"]

cpu_choice = random.choice(elements)

user_choice = input("Enter your choice:").lower()

if user_choice == cpu_choice:
    print("Draw!")
elif user_choice == "rock" and cpu_choice == "paper" or user_choice == "paper" and cpu_choice == "scissors" or user_choice == "scissors" and cpu_choice == "rock":
    print("You lost!")
else:
    print("You win!")

if user_choice not in elements:
    print("Invalid choice!")