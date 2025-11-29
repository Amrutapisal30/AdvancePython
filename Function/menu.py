def add():
    a=int(input("Enter a= "))
    b=int(input("Enter b= "))
    c=a+b  #c=20+10
    print("add= ",c)

def sub():
    a=int(input("Enter a= "))
    b=int(input("Enter b= "))
    s=a-b 
    print("sub= ",s)

def  mul():
    a=int(input("Enter a= "))
    b=int(input("Enter b= "))
    m=a*b 
    print("mul=",m)

def div():
    a=int(input("Enter a= "))
    b=int(input("Enter b= "))
    d=a/b
    print("div= ",d)


while True:
    print("""1.add
          2.sub
          3.mul
          4.div
          5.Exit""")
    ch=int(input("Enter ch="))
    if ch==1:
        add()
    elif ch==2:
        sub()
    elif ch==3:
        mul()
    elif ch==4:
        div()
    elif ch==5:
        break
    else:
        print("please enter valid choice")