num = int(input("Enter a number :  "))

print(f"\nThe Multiplication Table for {num} : ")
for i in range(1,11):
    print(f"{num} * {i} = {num * i}")