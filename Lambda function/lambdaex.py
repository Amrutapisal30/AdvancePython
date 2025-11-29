# Lambda function-  
# a function without a name is called as lambda function---anonymous function
# nameless function--- without name,single line of code,not return any value
# less code,nameless function,easy to implement
# used only for expression and not for loops and statements
# provide less readability

# def add():
#     a=20
#     b=10
#     c=a+b
#     print(c)

# add()

# #syntax= 
# varname=lambda arguments:expression
# add=lambda a=20,b=10 : a+b
# print(add())

# #to perform square of given no
# def square():
#     n=3
#     sq=n*n #n**2  sq=9
#     print(sq)

# square()

# #using lamda function 
# square=lambda n=3  : n**2
# print(square())

#to perform cube of given no using normal function and lambda function 
# def cube():
#     n=int(input("Enter n= "))
#     c=n**3
#     print("cube=",c)

# cube()

# #using lambda function
# cube=lambda n=int(input("Enter n= "))  : n**3
# print(cube())

# #3.to calcluate area of rectangle
# area=lambda l=4,b=5 :l*b
# print("area of rectangle= ",area())

# #4.To calcluate area of circle
# area=lambda r=int(input("Enter r= ")) : 3.14*r*r
# print("area of circle=",area())

# #5.to calculate simple intrest
# intrest=lambda p=4000,n=5,r=8 : (p*n*r)/100
# print("simple intrest=",intrest())

# #6.To convert string into uppercase
# upr=lambda s="hello word" :s.upper()
# print(upr())

# #7.To calculate length of the string 
# length=lambda s="kiran" :len(s)
# print("length of the string=",length())

# #8.To extract digits only
# # str="admin123"  #op-123                                             
# digit=lambda str="admin123" : [i for i in str if i.isdigit() ]
# print(digit())#['1', '2', '3']

# #9.To extract only alphabets op-admin
# al=lambda str="admin123" :[i for i in str if i.isalpha()]
# print(al()) #['a', 'd', 'm', 'i', 'n']

#Advantages and disadvantages of lambda function
# Advantages of lambda function-
#1)It contains single line of code 
#2)it is nameless function- a function without name
#3)it is used in Higher Order Function.
#4)Useful for Short-Term Needs
#5)Improves Readability
#6)easy to implement
#7)functional programming used
#8)used only for expression and not for loops and statements
#9)quick custimization and behaviour
#10)Memory Efficiency
#11)appliciable for many languages

#Disadvantages of lambda function-
#1)limitated to a single expression
#2)reduced readability
#3)No statements and control statements
#4)hard to reused
#5)limitated used in object oriented programming.
#6)cant handle muliple statements


#2.Difference between normal function and lambda function.
#   normal   function                          lambda function
#1.defined by def keyword                      defined by lambda keyword
#syntax   def fun_name():                      lambda argument:expression
#           statement

#2.it return integer                             it return function object
#You must use the return statement               There is no need of using the return statement.
#to return the values.

#3.excution time is slower                      excution time is faster
#4.it is multiline code                           it is single line of code
#5.debugging is easy                              debugging is harder

#6)   has a name                           name: anonymous (usually has   no name)      
                
# 7)for complex logic, multiple lines     use case: for short simple operation 
# 8) requires return for output            return : automatically returns 
# the expression     

# 1)Check if a number is even
even = lambda a = 10 : a%2==0
print("Is Even?", even())

# 2)Multiply three numbers
mul=lambda a=4,b=6,c=7 : a*b*c
print(mul())

# 3)Reverse a string
rev=lambda str="amruta" :str[::-1]
print(rev())  #aturma

 #4)to perform add,sub,mul,div 
                  #   12  8   20  5
cal= lambda x=10 ,y=2 :(x+y,x-y,x*y,x/y)
print(cal())#(12, 8, 20, 5.0)























