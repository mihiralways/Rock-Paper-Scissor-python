"""
WORKFLOW OF PROJECT 
1 -  Input form user (Rock, Paper, Scissors)
2 - Computer choice (computer will chose randomly not conditionaly)
3 -  Result print 

Cases:
A - Rock 
Rock - Rock = tie
Rock - Paper = Paper win
Rock - Scissors = Rock win

B - Paper 
Paper - Rock =  Paper win 
Paper - Paper = tie
Paper - Scissors = Scissors win 

C - Scissors 
Scissor - Scissor = tie 
Scissor - Rock = Rock win 
Scissor - Paper =  Scissors win

"""

import random 
item_list = ["Rock", "Paper", "Scissors",]

user_choice = input("Enter your move = Rock, Paper, Scissor=")
computer_choice = random.choice(item_list)

print(f"User choice =  {user_choice}, Coomputer choice = {computer_choice}")

if user_choice == computer_choice:
    print("Both choice is the same: = Macth tie")
    
elif user_choice == "Rock":
    if computer_choice ==  "Paper":
        print("Paper coverd the Rock  = Computer win")
    else: 
        print("Rock smashes the Scissor =  You win")
        
elif user_choice == "Paper":
    if computer_choice == "Scissor":
        print("Scissor cut the Paper = Computer win")
    else:
        print("Paper coverd the Rock = You win")
        
elif user_choice == "Scissor":
    if computer_choice == "Paper":
        print("Scissor cut the Paper = You win")
    else:
        print("Rock smashes the Scissor = Computer win")

elif user_choice not in item_list:
    print("Invalid input, Please enter the valied choice like Rock Paper or Scissor")
    