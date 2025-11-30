# Write a program to mine a log file and find out whether it contains ‘python’.

def make_logfile():
    with open("Log_File.txt","w") as file_make:
        file_make.write('''2025-07-12 12:00:01 - User logged in.
2025-07-12 12:01:45 - User started running Python script.
2025-07-12 12:03:10 - Task completed successfully.
2025-07-12 12:04:00 - Logging out.''')

make_logfile()

def find_python():
    with open("Log_File.txt","r") as find_py:
        text = find_py.read().lower()

        if "python" in text:
            print("Found ! ")
        else:
            print("Not Found ! ")

find_python()

        