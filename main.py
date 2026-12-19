import random

def snake_water_gun():
    print("===== SNAKE WATER GUN GAME =====")
    print("1. Snake 🐍")
    print("2. Water 💧")
    print("3. Gun 🔫")

    choices = {
        1: "Snake",
        2: "Water",
        3: "Gun"
    }

    user_score = 0
    computer_score = 0

    while True:
        try:
            user = int(input("\nEnter your choice (1-3) or 0 to quit: "))

            if user == 0:
                break

            if user not in choices:
                print("Invalid choice! Try again.")
                continue

            computer = random.randint(1, 3)

            print("You chose:", choices[user])
            print("Computer chose:", choices[computer])

            if user == computer:
                print("It's a Draw!")

            elif (user == 1 and computer == 2) or \
                 (user == 2 and computer == 3) or \
                 (user == 3 and computer == 1):

                print("Congratulations! You Win!")
                user_score += 1

            else:
                print("Computer Wins!")
                computer_score += 1

            print("\n--- SCOREBOARD ---")
            print("Your Score:", user_score)
            print("Computer Score:", computer_score)

        except ValueError:
            print("Please enter a valid number!")

    print("\n===== FINAL RESULT =====")
    print("Your Score:", user_score)
    print("Computer Score:", computer_score)
    if(user_score > computer_score):
        print("You are the overall winner! 🎉")
    elif(user_score < computer_score):
        print("Computer is the overall winner! 🤖")
    else:
        print("It's a tie overall! 🤝")
    print("Thanks for playing!")

snake_water_gun()