# class Parent:
#     def property(self):
#         print("Farm and Home")

# class Child:
#     def property(self):
#         print("BMW car,gold,Bunglow")

# p=Parent()
# p.property()

# c=Child()
# c.property()

#with inheritance-Run time polymorphism -method overridding
class Parent:
    def property(self):
        print("Farm and Home")

class Child(Parent):
    def property(self):
        print("BMW car,gold,Bunglow")

c=Child()
c.property()

# class Parent:
#     def property1(self):
#         print("Farm and Home")

# class Child(Parent):
#     def property2(self):
#         print("BMW car,gold,Bunglow")

# c=Child()
# c.property1()
# c.property2()

# super- to access parent class variables,methods,and constructor in child class
class Parent:
    def property(self):
        print("Farm and Home")

class Child(Parent):
    def property(self):
        super().property()
        print("BMW car,gold,Bunglow")

c=Child()
c.property()

# #Farm and Home
# #BMW car,gold,Bunglow
