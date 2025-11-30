# Can you change the self-parameter inside a class to something else (say
# “harry”). Try changing self to “slf” or “harry” and see the effects.

class change:
    def mychoice(slf,name,roll_no):
        slf.naam = name
        slf.roll = roll_no

    def print(slf):
        print(slf.naam,slf.roll)

chaang = change()
chaang.mychoice("Shubham",2189)
chaang.print()