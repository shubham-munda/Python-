# Write a program to print the following star pattern.
#  *
# ***
# ***** for n = 3

n = int(input("Enter a Number : "))
i = 1
while(i <= n):
    j = 1
    while(j <= n-i):
        print(" ", end="")
        j += 1

    k = 1
    while(k <= i*2-1):
        print("*", end="")
        k += 1
    
    i += 1
    print("\n")