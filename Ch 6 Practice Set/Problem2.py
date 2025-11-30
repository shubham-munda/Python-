sub1 = int(input("Enter Marks of Sub1 : "))
sub2 = int(input("Enter Marks of Sub2 : "))
sub3 = int(input("Enter Marks of Sub3 : "))

total = (((sub1+sub2+sub3)/300)*100)

if((sub1 >= 33) and (sub2 >= 33) and (sub3 >= 33) and (total >= 40)):
    print("User Passed")
else:
    print("User failed")
