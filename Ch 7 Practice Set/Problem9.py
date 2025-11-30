num = int(input("Enter a Number :  "))
i = 0
while(i < num):
    j = 0
    while(j < num):
        if((i == 0 ) or (j == 0) or (i == num-1) or (j == num-1)):
            print("*",end="")
        else:
            print(" ",end="")
        j += 1
    print()
    i += 1