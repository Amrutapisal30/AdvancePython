class Employee:
    def __init__(self,id,name,sal):
        self.id=id
        self.name=name
        self.sal=sal
    
    def display(self):
        print(f"id ={self.id}  name={self.name} sal={self.sal}")

emp1=Employee(1,'john',56000)
emp1.display()

emp2=Employee(2,'blake',78000)
emp2.display()

emp3=Employee(3,'tiger',68000)
emp3.display()

emp4=Employee(4,'scott',34000)
emp4.display()

emp5=Employee(5,'joe',98000)
emp5.display()

