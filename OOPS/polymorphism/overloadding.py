# class MathUtil {
#     int add(int a, int b) 
#     { 
#         return a + b;
#      }
#     double add(double a, double b) 
#     { 
#         return a + b; 
#     } // same name, different types
# }

# public class Test {
#     public static void main(String[] args) {
#         MathUtil m = new MathUtil();
#         System.out.println(m.add(2, 3));     // calls int version
#         System.out.println(m.add(2.5, 3.5)); // calls double version
#     }
# }

# class Multi:
#    def add(self, a,b):
#      return a+b

#    def add(self, a,b,c):
#         return a+b+c
   
# m1=Multi()
# print(m1.add(3,4))
# print(m1.add(3,6,7))
# print(m1.add(3,6,7,7))
# print(m1.add(3,6,7,8,9))
     

#default arguments or *args-if you dont know how many arguments 
# that will be passed into your function
#add a *before the parameter name in the function defination

def sum(*args):
    total=0
    for i in args:
        total=total+i
    print("total=",total)


sum(2,3)  #5
sum(3,4,5)#12
sum(10,20,30,40,50)#150
sum(7,6,5,4,3,2)

#to perform multiplication of all elements
def multiply(*args):
    result = 1
    for i in args:
        result = result*i
    print("product =", result)
multiply(2, 3)
multiply(3, 4, 5)
multiply(6, 7, 8, 9)
multiply(1, 2, 3, 4, 5)

# def person(*args):
#     print(args[2])#martin

# person("john","blake","martin","tiger")





#**kwrgs- arbitary keyword arguments
def person(**kwrgs):
    #print(kwrgs)
    print(kwrgs['fname'])#john

person(fname='john',lname='deo')

#to display youngest and oldest person
def person1(**kwrgs):
    people = kwrgs.get('emp') or  []
    print(people)#[('john', 34), ('tiger', 64), ('blake', 78), ('scott', 27)]

    youngest = min(people, key=lambda x:x[1])
    oldest = max(people, key=lambda x:x[1])
    print(f"Youngest : {youngest[0]}, Oldest : {oldest[0]}")

person1(emp=[('john',34),('tiger',64),('blake',78),('scott',27)])



def person1(**kwargs):
    for key,value in kwargs.items():
        values = dict(value)
        old = max(values.values())
        young = min(values.values())
        for k , v in values.items():
            if v == old:
                print(f"oldest person = {k} : {v}")
            elif v == young:
                print(f"youngest person = {k} : {v}")
        

person1(age=[('john' , 34) , ('tiger' , 64) , ('blake' , 78) , ('scott' , 27)])


#generator-
# A generator in Python is a special type of function that allows you 
# to generate values one at a time using he yield keyword, instead of returning
# them all at once with return.

# 🧠 Why use generators?

# ✅ Memory Efficient — It doesn’t store all values in memory.
# ✅ Fast — Generates values on demand.
# ✅ Useful for large datasets — like reading large files or streaming data.

# 🔹 Example 1: Simple Generator
def my_generator():
    yield 1
    yield 2
    yield 3
    yield 4
   

gen = my_generator()

print(next(gen))  # 1
print(next(gen))  # 2
print(next(gen))  # 3
print(next(gen))  #4
# print(next(gen))  # error

#callback function and clouser
# A callback function is a function that is passed as an argument to another function,
# and is called ("called back") inside the outer function.

# A closure is a function that remembers the variables from its enclosing scope,
# even if the outer function has finished executing.
def outer():
     def inner():
         return 1
     return 'hello'





















