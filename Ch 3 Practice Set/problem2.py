naam = input("Enter your Name :  ")
date = input("Enter Date :  ")
letter = '''
Dear <|Name|>,
You are selected!
<|Date|>
'''
print(letter.replace("<|Name|>",naam).replace("<|Date|>",date))
