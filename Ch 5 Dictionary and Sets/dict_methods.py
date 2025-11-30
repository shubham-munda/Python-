marks = {
    "name" : "Shubham",
    "cgpa" : 7.71,
    0 : "values"
}


print(marks.items())
print(marks.keys())
print(marks.values())

marks.update({0: "Life"})
marks.update({0: "Life","fun" : 0})
marks.update({"shu" : 90})
print(marks)

print(marks.get("name"))  #Gives none when value not found
print(marks["name"]) #gives Error When value not found
