# class Add:
#     def display(self,a,b,c):
#         print("Add:",a+b+c)
# class Sub:
#     def display(self,a,b,c):
#         print("Sub:",a-b-c)
# a=Add()
# s=Sub()
# a.display(10,20,30)
# s.display(1,2,3)
class Detials:
    def show(self,city,age=0,name=""):
        if age==0:
            print("Name:",name)
        elif city=="":
            print("Name:",name)
            print("Age",age)
        else:
            print("Name:",name)
            print("Age:",age)
            print("City:",city)
d=Detials()
d.show("Susmi")
d.show("Susmi",20)
d.show("Susmi",21,"Trichy")


