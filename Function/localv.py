# a=20  #global variable
# b=10
# def f1():
#     a=5  #local variable
#     b=6
#     c=a+b
#     print(c)

# def f2():        
#     c=a-b
#     print(c)

# f1()
# f2()


# print("we are in Global scope")
# x=100
# y=200

# def f1():
#     a=50
#     b=60
#     print("we are in local scope")
#     print(a,b)

# print(x,y)
# f1()

# we are in Global scope
# 100 200
# we are in local scope
# 50 60

# print("we are in Global scope")
# x=100
# y=200

# def f1():
#     a=50
#     b=60
#     print("we are in local scope")
#     print(a,b)
#     print(x,y)

# f1()

# we are in Global scope
# we are in local scope
# 50 60
# 100 200


print("we are in Global scope")
x=100
y=200

def f1():
    a=50
    b=60
    global x
    x=x+10
    print(x)

f1()

# we are in Global scope
# 110
#difference between local variable and global variable

# local variable                                Global variable
# 1)is declared inside a function               is declared outside of a function
# 2)accessible only within that function        accessible to anywhere in the program
# 3) can not be used outside that function      can be modified inside a function only if you use global
#  Free to modify inside its function     
#4) Stored in stack memory                      Stored in global memory
#5)Easier to debug (changes stay local)         Harder to debug (can change from anywhere)

