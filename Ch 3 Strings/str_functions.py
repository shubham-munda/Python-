name = "shubham"

print(len(name))
print(name.endswith("bham"))
print(name.startswith("Shu"))

print(name.capitalize())  #First Letter of the String is capitalize

print(name.count("a"))  # counts the total number of occurrences of any character.

print(name.find("ubh")) #This function friends a word and returns the index of first occurrence 
                        # of that word in the string.

word = "hello World" 
print(word.replace("World","Shubham")) #This function replace the old word with
                                       #new word in the entire string

print(word.title()) 
print(word.swapcase())