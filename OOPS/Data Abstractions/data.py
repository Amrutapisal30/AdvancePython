from abc import ABC, abstractmethod
class Student(ABC):
    def details(self):   #non abstract method
        print("hello students")

    @abstractmethod   #decorator  #abstract method
    def show(self):
        pass

class TKA(Student):
    def show(self):
      print("Python course")

t=TKA()
t.details()
t.show()
# Interface-
# only contains abstract methods
# Abstract class - contains abstract method and non abstract method
# Interface-  contains  abstract method 

# abstract class and interface-- we can not create instance of class (object)


