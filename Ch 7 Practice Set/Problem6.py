#  Write a program to calculate the factorial of a given number using for loop

num = int(input("Enter a Number :  "))

i = 1
sum = 1

for i in range(1,num+1):
    sum = sum*i

print("The Factorial of the Number {num} is : ",sum)