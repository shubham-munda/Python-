# Write a program to find the sum of first n natural numbers using while loop.

num = int(input("Enter a Number :  "))
i = 1
sum = 0
while (i <= num):
    sum = sum + i
    i = i + 1


print(f"The sum of the {num} Natural Number is :  ",sum)