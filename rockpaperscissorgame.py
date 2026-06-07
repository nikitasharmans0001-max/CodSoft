print("----------Stone Paper Scissor Game---------")
# Workflow of project:
# 1. Input from user (Rock, Paper, scissor)
# 2. Computer choice(Computer will choose Randomly not conditionally)
# 3. Result print

# Cases:
# A- Rock
# Rock - Rock= tie  
# Rock - Paper=Paper Win 
# Rock - Scissor = Rock Win 

# B - Paper
# Paper - Paper=tie 
# Paper - Rock = Paper Win 
# Paper - Scissor = Scissor Win 
 
# C- Scissor
# Scissor - Scissor = tie 
# Scissor - Rock = Rock Win 
# Scissor - Paper = Scissor Win

import random
n=int(input("Enter how many rounds would you like to play: "))
for i in range(n):
    item_list=["Rock","Paper","Scissor"]
    user_choice=input("Enter your move: Rock, Paper, Scissor = ")
    comp_choice=random.choice(item_list)
    print(f"User Choice: {user_choice}, Computer Choice: {comp_choice}")
    if user_choice==comp_choice:
        print("Both choose same: = Match Tie")
    elif user_choice=="Rock":
        if comp_choice=="Paper":
            print("Paper covers Rock = Computer Win")
        else:
            print("Rock smashes Scissor = You Win")
    elif user_choice=="Paper":
        if comp_choice=="Rock":
            print("Paper covers Rock = You Win")
        else:
            print("Scissor cuts paper = Computer Win")
    elif user_choice=="Scissor":
        if comp_choice=="Rock":
            print("Rock smashes Scissor = Computer Win")
        else:
            print("Scissor cuts the paper = You Win")

