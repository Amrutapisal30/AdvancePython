class Car:
    def __init__(self,model_no,name,price):
        self.model_no=model_no  #intance variable
        self.name=name
        self.price=price


obj1=Car(101,'BMW',970000)
print(obj1.model_no)
print(obj1.name)
print(obj1.price)

obj2=Car(102,'Punch',78000)
print(obj2.model_no)
print(obj2.name)
print(obj2.price)