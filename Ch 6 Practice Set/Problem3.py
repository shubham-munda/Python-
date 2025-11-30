comm = input("Enter Comment :  ")

if ("Make a lot of money" in comm.lower() or
    "buy now" in comm.lower() or 
    "subscribe this" in comm.lower() or 
    "click this" in comm.lower() ): 
    print("This comment is 'Spam Comment'. ")
else:
    print("This comment is not 'Spam Comment'. ")