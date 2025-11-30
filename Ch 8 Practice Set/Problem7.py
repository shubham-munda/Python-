# Write a python function to remove a given word from a list ad strip it at the same
# time.

names = ["Shubham" , "Suman" , "Sudip" , "Sudipta" , "Mamun"]

def remove_strip(word , name_list):
    word = word.strip()
    result = [w.strip() for w in name_list if w.strip() != word]
    return result


word = input("Enter a Word to remove the List :  ")
names = remove_strip(word , names)
print("Updated List :  ",names)
