# Create a class with a class attribute a; create an object from it and  set ‘a’
# directly using ‘object.a = 0’. Does this change the class attribute?

class change_attribute:
    a = "I am Shubham"

object = change_attribute()
object.a = 0

print(f"{change_attribute.a}")
print(f"{object.a}")

# No, it doesnot change the class Attribute.