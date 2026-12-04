class Owner:
    def display_company(self):
        print("Apollo")
class Manager():
    def role(self):
        print("Cloud Intern")
class Employee(Owner,Manager):
    def name(self):
        print("Susmitha R")
c=Employee()
c.display_company()
c.role()
c.name()