# A file contains a word “Donkey” multiple times. You need to write a program
# which replace this word with ##### by updating the same file. 

# with open("Problem_4.txt","a+") as prob4:
#     prob4.write('''The donkey is a stubborn animal.
# Many people call someone lazy a donkey.
# DONKEY should be replaced too.
# Donkeys are common in villages.
# ''')


def donkey_replace():

    with open("Problem_4.txt","r") as prob4:
        # prob4.seek(0)
        content = prob4.read().lower()

        content = content.replace("donkey","#####")
    
    with open("Problem_4.txt","w") as prob4:
        prob4.write(content)


donkey_replace()