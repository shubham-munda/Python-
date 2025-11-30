# Question :- Write a python program to print the contents of a directory using the os module.
# Search online for the function which does that.

# We did it with the help of chatgpt

import os

# Ask user for a directory path
path = input("/Python")

try:
    # List contents of the specified directory
    contents = os.listdir(path)

    print("\nDirectory contents:")
    for item in contents:
        print(item)

except FileNotFoundError:
    print("The directory does not exist.")
except PermissionError:
    print("You don't have permission to access this directory.")

    # we also did question 5 with ai help as it automatically comments it

