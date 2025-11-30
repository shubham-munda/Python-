# Write a program to find out the line number where python is present from queue

def file_check():
    with open("Log_File.txt","a") as file_check:
        pass

def find_pylineno():
    
    file_check()

    with open("Log_File.txt","r") as find_py:
        content = find_py.readlines()

        found = False

        for index , line in enumerate(content,start = 1):
            if "python" in line.lower():
                print(f"Python is found at line {index}.")
                found = True
        
        if not found:
            print("Python not Found.")

find_pylineno()