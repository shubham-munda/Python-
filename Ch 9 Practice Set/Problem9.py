# Write a program to find out whether a file is identical & matches the content of
# another file.

file1 = input("Enter file 1 name : ")
file2 = input("Enter file 2 name : ")

def copy_file_check():

    with open(f"{file1}","r") as check1:
        content1 = check1.read().lower().strip() 

    with open(f"{file2}","r") as check2:
        content2 = check2.read().lower().strip()

    print()

    if content1 == content2 :
        print(f"File1 ({file1}) and file2 ({file2}) are identical.")
    else:
        print("They are not identical.")

copy_file_check()
    