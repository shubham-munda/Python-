# Break Statements
# ‘break’ is used to come out of the loop when encountered. It instructs the program to –
# exit the loop now.

name = ["Shubham" , "Rajesh" , "Rahul" , "Devki"  , "pOOja"]

for items in name:
    print(items)
    if items == "Rahul":
        break


# THE CONTINUE STATEMENT
# ‘continue’ is used to stop the current iteration of the loop and continue with the next
# one. It instructs the Program to “skip this iteration”.

print("\n Continue Statement \n")

name = ["Shubham" , "Rajesh" , "Rahul" , "Devki"  , "pOOja"]

for items in name:
    if items == "Rahul":
        continue
    print(items)


# PASS STATEMENT
# pass is a null statement in python.
# It instructs to “do nothing”.

l = [1,7,8]
for item in l:
    pass   