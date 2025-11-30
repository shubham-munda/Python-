marks = int(input("Enter Marks :  "))

if((90 <= marks) and (marks <= 100)):
    print("Grade : Ex")
elif((80 <= marks) and (marks <= 89)):
    print("Grade : A")
elif((70 <= marks) and (marks <= 79)):
    print("Grade : B")
elif((60 <= marks) and (marks <= 69)):
    print("Grade : C")
elif((50 <= marks) and (marks <= 59)):
    print("Grade : D")
elif((0 <= marks) and (marks <= 49)):
    print("Grade : F")
else:
    print("Marks Entered is Incorrect.")
