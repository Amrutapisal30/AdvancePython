#Decorator- It  is a function that takes another function as input.
#add some extra functinality to it without modifying its original
#  code, and return a new function
# def deco(fun):
#     def inner():
#         fun()
#         print("Hello world")
#         print("Hello world")
#     return inner
# @deco
# def printer():
#     print("Hello world")
#     print("Hello world")
#     print("Hello world")
   

# printer()
#1)to calculate addition of 3 numbers without modifying the original function
# def hello(fun):
#     def inner():
#         result=fun()  #result=30
#         n3=int(input("Enter n3= "))
#         return result+n3
#     return inner

# @hello
# def sum():
#     n1=int(input("Enter n1=")) #10
#     n2=int(input("Enter n2= "))#20
#     total=n1+n2  #total=10+20  total=30
#     return total  #return 30

# print(sum())
#2)to calculate multiplication  of 3 numbers without modifying the original function

def deco(fun):
    def inner():
        res=fun()
        n3=int(input("Enter n3="))
        r=res*n3
        return r
    return inner
@deco
def mul():
    n1=int(input("Enter n1= "))
    n2=int(input("enter n2="))
    m=n1*n2
    return m

print(mul())

#4.Accept firstname  and lastname--- decorator function----- concatinate ---- 
# upper case
# firstname="john"
# lastname="deo"
def to_upper(fun):
    def inner():
        full_name = fun()
        return full_name.upper()
    return inner
@to_upper
def get_name():
    first_name = input("Enter first name: ") #john
    last_name = input("Enter last name: ")#deo
    return first_name + last_name #johndeo
print(get_name())

# op- JOHNDEO












