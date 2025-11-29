class Employee:
    company_name="wipro"#class variable
    def __init__(self,id,name,salary):
        self.id=id   #instance variable
        self.name=name
        self.salary=salary

    def display(self):  #instance method
        print(f"id :{self.id} name:{self.name} salary:{self.salary} comapny_name: {self.company_name} ")

    #local method
    def bonus(self):
        bonus=self.salary*10/100  #local variable
        total=self.salary+bonus   #56000+5600=61600
        print("total=",total)
    
    @classmethod
    def show(cls):
        print(f"company_name:{cls.company_name}")

    @staticmethod
    def addNum(num1,num2):
       result=num1+num2
       print("result=",result)

s1=Employee(1,'rutuja',56000)
s1.display()
s1.bonus()
print(s1.company_name)
print(Employee.company_name)
s1.show()
Employee.show()
s1.addNum(100,200)

s2=Employee(2,'rohini',23000)
s2.display()
s2.bonus()

s3=Employee(3,'pooja',67000)
s3.display()
s3.bonus()
s3.addNum(20,30)

