#2)without return type with parameter
def add(a,b):
    c=a+b
    print("add=",c)

add(10,20)
#1area of reactangle()

def rect(l,b):
    area=l*b
    print("Area of rectangle= ",area)

rect(4,5)
#2.area of circle
def circle(r):
    area=3.14*r*r
    print("area of circle=",area)

circle(2)
#3.factorial
def fact(n):
    f=1
    for i in range(1,n+1):
        f=f*i
    print("factorial=",f)

fact(4)
#4.greater no 

def greater(a,b,c):
    if a>b and a>c:
        print("a is greater")
    elif b>a and b>c:
        print("b is a greater")
    else:
        print("c is a greater")

greater(34,56,23)
