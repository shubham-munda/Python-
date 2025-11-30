num1 = int(input("Enter num1 :  "))
num2 = int(input("Enter num2 :  "))
num3 = int(input("Enter num3 :  "))
num4 = int(input("Enter num4 :  "))


if((num1 > num2)&(num1 > num3)&(num1 > num4)):
    largest = num1
elif((num2 > num3) & (num2 > num4)):
    largest = num2
elif (num3 > num4):
    largest = num3
else:
    largest = num4

print("The largest of the Four numbers are :  ",largest)


