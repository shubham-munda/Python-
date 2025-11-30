# Write a program to read the text from a given file ‘poems.txt’ and find out
# whether it contains the word ‘twinkle’.

# Here the below code made a poem.txt file and enter this poem in it and print it.
''' 
with open("poems.txt","a+") as poet:
    poet.write("""
               Twinkle, twinkle, little star  
               How I wonder what you are!  
               Up above the world so high,  
               Like a diamond in the sky.

               When the blazing sun is gone,  
               When he nothing shines upon,  
               Then you show your little light,  
               Twinkle, twinkle, all the night.

               Then the traveler in the dark  
               Thanks you for your tiny spark;  
               He could not see which way to go,  
               If you did not twinkle so.

               In the dark blue sky you keep,  
               And often through my curtains peep,  
               For you never shut your eye  
               Till the sun is in the sky.

               As your bright and tiny spark  
               Lights the traveler in the dark—  
               Though I know not what you are,  
               Twinkle, twinkle, little star.
               """)
    poet.flush() #Saves the changes made by you
    poet.seek(0) #Move to first line or text from last or anywhere
    text = poet.read()
    print(text)
'''

# Here real code

# with open("poems.txt","r") as file_poem:
#     text = file_poem.read().split()
#     if "twinkle" in text :
#         print("This file poems.txt contains word 'twinkle'.")
#     else:
#         print("This file poems.txt does not contains word 'twinkle'. ")

# Here other option

import re

with open("poems.txt","r") as file_poem:
    text = file_poem.read().lower()

    if re.search(r"\btwinkle\b", text):
        print("This file poems.txt contains word 'twinkle'.")
    else: 
        print("This file poems.txt does not contain word 'twinkle'. ")
         