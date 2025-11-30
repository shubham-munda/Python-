def enter_score():
    score = int(input("Enter Your Score :  "))
    return score

def file_check():
    with open("High_Score.txt","a") as game_score:
        pass
    
def open_file():

    file_check()

    with open("High_Score.txt","r") as game_score:
        hi_score = game_score.read().strip()

        if(hi_score == ""):
            hi_score = 0
        else:
            hi_score = int(hi_score)

        score = enter_score()

        if(hi_score < score):
            hi_score = score
            with open("High_Score.txt","w") as new_score:
                new_score.write(str(hi_score))
                print(f"Score Updated ! New High Score is : {hi_score}")
        else:
            print(f"Current High Score : {hi_score}")


open_file()