# class Animal:
#     def eat(self):
#         print("Animal is eating")

# class Dog(Animal):
#     def bark(self):
#         print("Dog is barking")
# class Cat(Animal):
#     def meow(self):
#         print("Cat is meow")
# d1=Dog()
# c1=Cat()
# d1.eat()
# c1.eat()
# d1.bark()
# c1.meow()


class College:
    def __init__(self,cname):
        self.cname=cname
class Professor(College):
    def __init__(self, cname,pname):
        self.cname=cname
        self.pname=pname
    def professor_name(self):
        print("COLLEGE NAME:",self.cname)
        print("PROFESSOR NAME:",self.pname)
class Student(College):
    def __init__(self, cname,sname):
            self.cname=cname
            self.sname=sname
    def student_name(self):
        print("COLLEGE NAME:",self.cname)
        print("STUDENT NAME:",self.sname)
p1=Professor("SIGC","VPS")
p1.professor_name()
s1=Student("SIGC","SUSMI")
s1.student_name()
