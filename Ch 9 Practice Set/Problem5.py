# Repeat program 4 for a list of such words to be censored.

def file_check():
    with open("prob5.txt","w") as cleaner:
        cleaner.write("Fuck You I Love U")


word_list = ["Dumbass","Baka","Fuck"]

def word_remover():

    file_check()

    with open("prob5.txt","r") as cleaner:
        content = cleaner.read().lower()

        for word in word_list:
            content = content.replace(word.lower(),"######")
    
    with open("prob5.txt","w") as cleaner:
        cleaner.write(content)

word_remover()