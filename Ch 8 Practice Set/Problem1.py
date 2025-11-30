# Write a program using functions to find greatest of three numbers.

def find_greatest(num1,num2,num3):
    if(num1 > num2 and num1 > num3):
        greatest = num1
    elif(num2 > num3):
        greatest = num2
    else:
        greatest = num3

    return greatest

number1 = int(input("Enter Number 1 :  "))
number2 = int(input("Enter Number 2 :  "))
number3 = int(input("Enter Number 3 :  "))

largest = find_greatest(number1, number2, number3)    

print()
print(f"The largest of the Three Numbers {number1} , {number2} , {number3} is : {largest}")