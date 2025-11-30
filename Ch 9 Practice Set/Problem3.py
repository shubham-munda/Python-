# Write a program to generate multiplication tables from 2 to 20 and write it to the
# different files. Place these files in a folder for a 13 – year old.


import os 
fol_name = "Multiplication_Table"
if not os.path.exists(fol_name):
    os.mkdir(fol_name)

i = 2
while (i <= 20):
    file_path = os.path.join(f"{fol_name}",f"{i}_Table.txt")
    with open(f"{file_path}","w") as multi_table:
        j = 1
        while (j <= 10):
            multi_table.write(f"{i} * {j} = {i*j} \n")
            j = j+1
    i = i+1
