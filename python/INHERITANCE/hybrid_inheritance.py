class Father:
    def car(self):
        print("Father has car")
class Mother:
    def house(self):
        print("Mother has house")
class Son(Father,Mother):
    def bike(self):
        print("Son has bike")
class Daughter(Father):
    def scoter(self):
        print("daughter has scooty")
s1=Son()
d1=Daughter()
s1.car()
s1.house()
s1.bike()
d1.car()
d1.scoter()