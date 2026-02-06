import random

print("🎮 Rock Paper Scissors Game")

while True:
    user = input("\nChoose rock, paper, or scissors: ").lower()

    choices = ["rock", "paper", "scissors"]
    computer = random.choice(choices)

    print("Computer chose:", computer)

    if user == computer:
        print("🤝 It's a tie!")

    elif user == "rock" and computer == "scissors":
        print("🎉 You win!")

    elif user == "paper" and computer == "rock":
        print("🎉 You win!")

    elif user == "scissors" and computer == "paper":
        print("🎉 You win!")

    elif user in choices:
        print("❌ You lose!")

    else:
        print("⚠️ Invalid choice")

    play_again = input("Play again? (yes/no): ").lower()
    if play_again == "no":
        print("👋 Thanks for playing!")
        break
