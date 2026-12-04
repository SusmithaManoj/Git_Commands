# Single inheritance
# class vehicle:
#     def start(self):
#         print("vehicle is starting")
# class car(vehicle):
#     def drive(self):
#         print("car is moving")
# c1=car()
# c1.start()
# c1.drive()
# class Animal:
#     def eat(self):
#         print("animal is eating")
# class lion(Animal):
#     def roar(self):
#         print("sounds like roar")
# a1=lion()
# a1.eat()
# a1.roar()
class Person:
    def __init__(self,name):
        self.name=name
    def display_name(self):
        print("Name",name)
class  student(Person):
    def __init__(self, marks,name):
        super().__init__(name)
        self.marks=marks
    def display_marks(self):
        print("Marks",marks)
name=input("Enter the name:")
marks=input("Enter marks")

p1=student(name,marks)
p1.display_name()
p1.display_marks()

