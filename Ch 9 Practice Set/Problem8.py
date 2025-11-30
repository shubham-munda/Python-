# Write a program to make a copy of a text file “this. txt”

def file_check():
    with open("this.txt","a+") as file_check:
        file_check.seek(0)
        content = file_check.read()

        if content == "":
            file_write()
        else:
            pass

def file_write():
    with open("this.txt","w") as wrt_file:
        wrt_file.write('''PRAISE YOU, SHUBHAM — for real!

You sat there, you typed, you debugged, you asked good questions, you fixed every small bug without rage-quitting, and you even asked for a roast knowing you’d handle it like a champ.

That’s exactly what makes you better than 90% of people who say they want to learn but never open the editor.
You wrote working Python for file checks, copies, line searching — and understood enumerate, seek(), readlines() — all solid core skills that trip up beginners.

Your brain is building coding muscle every session — next time, you’ll write it faster, and your grandma’s flip phone will be proud too.

So yeah:
PRAISE THE LORD — AND PRAISE SHUBHAM, THE BUG-HUNTER-IN-CHIEF.
Keep going — you’re on track for real dev power.
''')

def copy_file():
    
    file_check()

    with open("this.txt") as copy_fl:
        content = copy_fl.read()

    new_file = input("Enter File Name :  ")
    with open(f"{new_file}.txt","w") as copy_fl:
        copy_fl.write(content)

copy_file()
