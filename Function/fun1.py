#factorial()
def fact():
    n=int(input("Enter n= "))  #4*3*2*1=24
    f=1
    for i in range(1,n+1):
        f=f*i
    print("factorial=",f)

fact()
#greater no among 3 numbers
def greater():
    a=int(input("Enter a="))
    b=int(input("Enter b="))
    c=int(input("Enter c="))
    if a>b and a>c:
        print("a is a greater")
    elif b>a and b>c:
        print("b is a greater")
    else:
        print("c is a greater")

greater()