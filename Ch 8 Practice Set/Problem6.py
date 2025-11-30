# Write a python function which converts inches to cms.

def convert_cm(inches):
    return inches * 2.54

inches = int(input("Enter inches :  "))
cm = convert_cm(inches)

print(f"{inches} inches into cm is : {cm}")