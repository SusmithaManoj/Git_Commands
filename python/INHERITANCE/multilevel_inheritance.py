# class Grandfather:
#     def house(self):
#         print("Grandfather is having house")
# class father(Grandfather):
#     def car(self):
#         print("father is having car")
# class son(father):
#     def bike(self):
#         print("son is having bike")
# fam=son()
# fam.house()
# fam.car()
# fam.bike()

class Owner:
    def __init__(self,company):
        self.company=company
    def display_company(self):
        print("Company:",self.company)
class Manager(Owner):
    def __init__(self, role,company):
        Owner.__init__(self,company)
        self.role=role  
    def display_role(self):
        print("Role:",self.role)
class Employee(Manager):
    def __init__(self,name,role,company):
        Manager.__init__(self,role,company)
        self.name=name
    def display_name(self):
        print("Name",self.name)
name=input("Enter name:")
role=input("Enter role:")
company=input("Enter company:")

c=Employee(name,role,company)
c.display_company()
c.display_role()
c.display_name()