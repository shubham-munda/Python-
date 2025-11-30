# Write a recursive function to calculate the sum of first n natural numbers.

def natural_number(sum):
    if(sum == 0):
        return 1
    else:
        return sum + natural_number(sum-1)

num = int(input("Enter a Number :  "))

total_sum = natural_number(num)
print(f"The Total Sum of Numbers till {num} is : {total_sum}")