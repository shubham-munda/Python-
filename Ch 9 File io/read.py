# f = open("Ch_1_The_Last_Page.txt","r",encoding="utf-8")
# text = f.read()
# print(text)
# f.close

# pokkie = open("my_story.txt","w")
# pokkie.write("My name is Asura.")
# pokkie.close()

# moki = open("my_story.txt","r")
# text = moki.read()
# print(text)
# moki.close()

lutwi = open("my_story.txt","a+")
lutwi.write("Asura is Good and Asura is also Bad.")
lutwi.flush()
lutwi.seek(0)
old_content = lutwi.read()
print(old_content)