'''
W is used for Water
G is used for Gun
S is used for Snake
'''

gamedict = { "w" : 1 , "g" : 0 , "s" : -1} # I know it is useless but i used it reference to build after that i made reversedict for output.
reversedict = {1 : "Water" , 0 : "Gun" , -1 : "Snake"}

# Computer Choice
import random
comp_choice = random.choice([1,0,-1])

# Here takes input from User
pick_me = input("Enter Your Choice :  ")
pick_me2 = pick_me[0].lower()  

# Conversion of user Input 
your_choice = gamedict[pick_me2]

print(f"Your choice is {reversedict[your_choice]} and Computer's Choice is {reversedict[comp_choice]}.")

# main code
if(comp_choice == your_choice):
    print("It is a DRAW.")
else:
    if(comp_choice == 1 and your_choice == 0):
        print("You LOSE ! Computer WIN.")
    elif(comp_choice == 1 and your_choice == -1):
        print("You WIN ! Computer LOSE.")
    elif(comp_choice == 0 and your_choice == 1):
        print("You WIN ! Computer LOSE.")
    elif(comp_choice == 0 and your_choice == -1):
        print("You LOSE ! Computer WIN.")
    elif(comp_choice == -1 and your_choice == 0):
        print("You WIN ! Computer LOSE.")
    elif(comp_choice == -1 and your_choice == 1):
        print("You LOSE ! Computer WIN.")    