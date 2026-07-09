import random

def get_computer_choice():
    choices = ['rock', 'paper', 'scissors']
    return random.choice(choices)

def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        return "tie"
    
    if (user_choice == 'rock' and computer_choice == 'scissors') or \
       (user_choice == 'scissors' and computer_choice == 'paper') or \
       (user_choice == 'paper' and computer_choice == 'rock'):
        return "user"
    else:
        return "computer"

def main():
    print("====================================")
    print("Welcome to Rock, Paper, Scissors!")
    print("====================================")
    print("Rules: Rock beats Scissors | Scissors beat Paper | Paper beats Rock\n")

    user_score = 0
    computer_score = 0
    round_number = 1

    while True:
        print(f"--- Round {round_number} ---")
      
        user_choice = ""
        while user_choice not in ['rock', 'paper', 'scissors']:
            user_choice = input("Enter your choice (rock, paper, scissors): ").strip().lower()
            if user_choice not in ['rock', 'paper', 'scissors']:
                print("Invalid input! Please type 'rock', 'paper', or 'scissors'.")

        computer_choice = get_computer_choice()
        
        print(f"\nYou chose: {user_choice.capitalize()}")
        print(f"Computer chose: {computer_choice.capitalize()}")

        winner = determine_winner(user_choice, computer_choice)
        
        if winner == "tie":
            print("👉 It's a tie!")
        elif winner == "user":
            print("🎉 You win this round!")
            user_score += 1
        else:
            print("😢 Computer wins this round!")
            computer_score += 1

        print(f"\nScoreboard -> You: {user_score} | Computer: {computer_score}")
        print("-" * 25)

        play_again = input("\nDo you want to play another round? (y/n): ").strip().lower()
        if play_again != 'y':
            break
            
        round_number += 1
        print()

    print("\n====================================")
    print("            FINAL SCORE             ")
    print("====================================")
    print(f"You won: {user_score} round(s)")
    print(f"Computer won: {computer_score} round(s)")
    
    if user_score > computer_score:
        print("\n🏆 Congratulations! You are the ultimate winner!")
    elif computer_score > user_score:
        print("\n🤖 Better luck next time! The computer won the match.")
    else:
        print("\n🤝 It's a complete draw overall!")
    print("Thanks for playing!")

if __name__ == "__main__":
    main()