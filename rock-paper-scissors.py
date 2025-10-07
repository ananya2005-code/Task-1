import random
print("Welcome to Rock, Paper, Scissors Game!")
print("Choices: rock, paper, scissors")

# User input
user_choice = input("Enter your choice: ").lower()

# Computer choice
choices = ["rock", "paper", "scissors"]
computer_choice = random.choice(choices)

print("Computer chose:", computer_choice)

# Game logic
if user_choice == computer_choice:
    print("It's a draw!")
elif (user_choice == "rock" and computer_choice == "scissors") or \
     (user_choice == "paper" and computer_choice == "rock") or \
     (user_choice == "scissors" and computer_choice == "paper"):
    print("You win!")
else:
    print("You lose!")
