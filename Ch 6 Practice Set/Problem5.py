inpu = input("Enter a Name :  ")

name = ["Shubham" , "Suman" , "Sudip" , "Sudipto" , "Akshay" , "Radhe Shayam"]

if inpu in name:
    find = name.index(inpu)
    print(f"{inpu} found at index : {find}.")
else:
    print(f"{inpu} not found.")