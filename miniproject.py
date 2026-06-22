# Rock Paper Scissor Game 
import random
item_list = ["Rock", "Paper", "Scissor"]
User_choice = input("Enter your move from(Rock,Paper,Scissor): ")
comp_choice = random.choice(item_list)

print(f"user choice = {User_choice}, Computer choice = {comp_choice}")

if(User_choice == comp_choice):
    print("Both chooses same: = Match Tie")

elif(User_choice == "Rock" ):
    if(comp_choice == "Paper"):
        print("Paper Fold Rock: = Computer Win")
    elif(comp_choice == "Scissor"):
        print("Rock Break Scissor: = User Win")

elif(User_choice == "Paper" ):
    if(comp_choice == "Scissor"):
        print("Scissor Cut Paper: = Computer Win")
    elif(comp_choice == "Rock"):
        print("Paper Fold Rock: = User Win")

elif(User_choice == "Scissor" ):
    if(comp_choice == "Rock"):
        print("Rock Break Scissor: = Computer Win")
    elif(comp_choice == "Paper"):
        print("Scissor Cut Paper: = User Win")

