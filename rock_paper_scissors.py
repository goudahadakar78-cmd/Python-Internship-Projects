# TASK 4: ROCK PAPER SCISSORS GAME

import random

choices = ["rock", "paper", "scissors"]
user_score = 0
computer_score = 0
tie_score = 0

print("========== ROCK PAPER SCISSORS ==========")

while True:
    print("\nChoose:")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")
    print("Type quit to stop playing.")

    user_input = input("Your choice: ").strip().lower()

    if user_input == "quit":
        break

    choice_map = {"1": "rock", "2": "paper", "3": "scissors"}
    user_choice = choice_map.get(user_input, user_input)

    if user_choice not in choices:
        print("Invalid choice. Please choose rock, paper, or scissors.")
        continue

    computer_choice = random.choice(choices)

    print("Your choice:", user_choice)
    print("Computer choice:", computer_choice)

    if user_choice == computer_choice:
        print("Result: It's a tie!")
        tie_score += 1
    elif (
        (user_choice == "rock" and computer_choice == "scissors")
        or (user_choice == "scissors" and computer_choice == "paper")
        or (user_choice == "paper" and computer_choice == "rock")
    ):
        print("Result: You win!")
        user_score += 1
    else:
        print("Result: Computer wins!")
        computer_score += 1

    print(f"Score - You: {user_score} | Computer: {computer_score} | Ties: {tie_score}")

    play_again = input("Play another round? (yes/no): ").strip().lower()
    if play_again not in ("yes", "y"):
        break

print("\n========== FINAL SCORE ==========")
print("Your score:", user_score)
print("Computer score:", computer_score)
print("Ties:", tie_score)
print("Thanks for playing!")
