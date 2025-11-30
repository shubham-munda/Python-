# Write a program to find whether a given number is prime or not.

num = int(input("Enter a Number :  "))

i = 2
isprime = True
while(i <= num//2):
    if (num%i == 0):
        isprime = False
        break
    i = i+1

if(num <= 1):
    isprime = False

if(isprime):
    print(f"The Entered Number {num} is a 'Prime Number'. ")
else:
    print(f"The Entered Number {num} is not a 'Prime Number'. ")