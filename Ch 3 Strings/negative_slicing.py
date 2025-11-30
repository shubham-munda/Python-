name = "Shubham"

#Negative Slicing starts from end of String(-1) to Start of String(-Length)
#Here in name m is -1 ,a is -2 ,h is -3 and so  on till S is -7

short = name[-7:-2]

name1 = name[:6] #Here bank before coln means 0
name3 = name[0:6] #Here results are same

name2 = name[1:] #Here blank means last length of the string
name4 = name[1:7]  #Here results are same

numo = "0123456789"


print(short) 
print(name1)
print(name3)
print(name2)
print(name4)
print(numo[1:9:2]) #Here triple colon means we first letter from 1:9 then from here we skip 2 
                    #eg 1 : 9 contains 12345678 and we skip 2 i.e. 1 3 5 7 