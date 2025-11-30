# Write a python function to print first n lines of the following pattern:
# ***
# ** - for n = 3
# *

def pattern(m):
    if(m == 0):
        return
    pattern2(m)
    pattern(m-1)

def pattern2(n):
    if(n == 0):
        print()
    else:
        print("*",end="")
        pattern2(n-1)


num = int(input("Enter a Number :  "))
pattern(num)


# def pattern(n):
#     def pattern2(n):
#         if(n == 0):
#             return
#         else:
#             print("*",end="")
#             pattern2(n-1)
#     pattern2(n)
#     if(n == 0):
#         return 
#     else:
#         print()
#         pattern(n-1)

# num = int(input("Enter a Number :  "))
# pattern(num)