# Write a python program using function to convert Celsius to Fahrenheit.

def celsi_convert_fahren():
    celsius = int(input("Enter Temperature in Celsius :  "))
    fahrenheit = (celsius * (9/5)) + 32
    return fahrenheit

tem = celsi_convert_fahren()

print("The Current Temperature in Fahrenheit is :  ",tem)