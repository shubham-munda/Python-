import os

file_name = input("Enter File Name : ")
new_file_name = input("Enter New Name for the File : ")
os.rename(file_name,new_file_name)
