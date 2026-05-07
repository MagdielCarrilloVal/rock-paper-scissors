import random

elements = ["rock", "paper", "scissors"]

while True:
    cpu_choice = random.choice(elements)
    user_choice = input("Enter your choice (rock, paper, scissors):").lower()

    if user_choice not in elements:
        print("Invalid choice!")
        continue

    print(f'CPU Chose: {cpu_choice}')

    if user_choice == cpu_choice:
        print("Draw!")
    elif( (user_choice == "rock" and cpu_choice == "paper") or 
           (user_choice == "paper" and cpu_choice == "scissors") or 
           (user_choice == "scissors" and cpu_choice == "rock")
        ):
        print("You lost!")
    else:
        print("You win!")
    
    ans = input("You wanna still play?:")
    if ans != "yes":
        print("Thanks for playing")
        break