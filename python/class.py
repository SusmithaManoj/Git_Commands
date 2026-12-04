# ****CLASS AND OBJECT***
# class Employee:
#     def display(self):
#         print("Employee name:Susmitha")
#         print("Salary:10,000")
# e1=Employee()
# e1.display()

# ******USING CONSTRUCTOR*****( __INIT)
# class detials:
#     def __init__(self):
#         self.name="Susmitha"
#         self.age="26"
#     def display(self):
#         print("Name:",self.name)
#         print("Age:",self.age)
# s=detials().display()

# *****USING CONSTRUCTOR WITH PARAMETERS*****
# class student:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def display(self):
#         print("name:",self.name)
#         print("age:",self.age)
# s=student("yuvaraj",23)
# s.display()
# ******instance methods*****
class Mobile:
    def __init__(self,brand,price):
        self.brand=brand
        self.price=price
    def display(self):
        print("Brand:",self.brand)
        print("price:",self.price)
m1object=Mobile("Samsung","10,000")
m1object.display()
        