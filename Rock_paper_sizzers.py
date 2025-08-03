# Rock-Paper-Scissors Game
import random
import time
def Rock_Paper_scissors():
    while (True):
        print("\n")
        print("*********✨  Welcome To (Rock,Paper,scissors) Game  ✨*****************")
        choice = input("Want to play this game (Yes/No) : ").title()
        if (choice == 'Yes'):
            choose = input("Enter your choice (Rock(R),Paper(P),scissors(S)) 😊😊 : ").capitalize()
            time.sleep(2)
            while ( choose != 'R' and choose != 'S' and choose != 'P'):
                print("Incorrect choice..")
                print("Please, enter (R) for Rock , (P) for Paper , (S) for scissors !!")
                choose = input("Enter your choice (Rock(R),Paper(P),scissors(S)) 😊😊 : ").capitalize()
            time.sleep(2)
            print(f"You choose {choose} 👍👍")
            time.sleep(2)
            print("Computer choosing..💻")
            time.sleep(2)
            computer_choose = random.choice(["R","P","S"])
            print(f"Computer Choose {computer_choose} 💻")
            if (choose == 'R' and computer_choose == 'S'):
                print("You Won the match..🏆🏆")
            elif (choose == 'P' and computer_choose == 'R'):
                print("You Won the match..🏆🏆")
            elif (choose == 'S' and computer_choose == 'P'):
                print("You Won the match..🏆🏆")
            elif (choose == computer_choose):
                print("It's a Tie !! 😒")
            else:
                print("You Lose the game 😒😒")
        else:
            print(" -- Exited Game --")
            break