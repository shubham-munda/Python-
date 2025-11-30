'''
s = Snake
g = Gun
w = Water
'''
# Random Choice for Deciding Computer's Input
import random
comp_choice = random.choice([1,0,-1])

# Game Dictionary and reverse Dictionary for helping in the conversion of the numbers into strings
game_dict = {"water" : 1 , "gun" : 0 , "snake" : -1}
reverse_game_dict = {1 : "Water" , 0 : "Gun" , -1 : "Snake"}

# Take Input From User
user_choice = input("Enter Your Choice (Water / Snake / Gun) :  ").strip().lower()

# For Verifying only Given Input are passed invalid option code ends
if user_choice in game_dict:

    # Print User's and Computer's Choice
    print()
    print("The User's Choice is : ",user_choice.capitalize())
    print("The Computer's Choice is : ",reverse_game_dict[comp_choice])
    print()

    # Conditions for Winning and Losing and for Draw
    if(game_dict[user_choice] == comp_choice):
        print("Draw")
    elif((game_dict[user_choice] == 1 and comp_choice == 0) or
         (game_dict[user_choice] == 0 and comp_choice == -1) or
         (game_dict[user_choice] == -1 and comp_choice == 1) ):
        
        print("You Win")
    else:
        print("You Lose")
else:
    print("Invalid Input ! Please Enter (Water / Gun / Snake) only.")