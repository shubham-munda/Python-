number = []

num1 = int(input("Enter the first num :  "))
number.append(num1)
num2 = int(input("Enter the second num :  "))
number.append(num2)
num3 = int(input("Enter the third num :  "))
number.append(num3)
num4 = int(input("Enter the forth num :  "))
number.append(num4)

total= sum(number)   # here we can also use number[0]+number[1]+number[2]+number[3]

print("The Sum of the Numbers are : ",total)