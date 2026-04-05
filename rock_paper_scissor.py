
import random

choices = ["rock", "paper", "scissors"]

user_score = 0
computer_score = 0

def get_winner(user, computer):
    if user == computer:
        return "draw"
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        return "user"
    else:
        return "computer"

while True:
    print("\n--- Rock Paper Scissors ---")
    print("Score -> You:", user_score, "| Computer:", computer_score)

    user = input("Enter rock, paper, or scissors (or 'exit'): ").lower()

    if user == "exit":
        print("Final Score -> You:", user_score, "| Computer:", computer_score)
        print("Thanks for playing!")
        break

    if user not in choices:
        print("Invalid choice. Try again.")
        continue

    computer = random.choice(choices)
    print("Computer chose:", computer)

    winner = get_winner(user, computer)

    if winner == "draw":
        print("It's a draw!")
    elif winner == "user":
        print("You win! 🎉")
        user_score += 1
    else:
        print("Computer wins! 🤖")
        computer_score += 1