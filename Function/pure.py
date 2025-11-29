# #pure function
# def add(a,b):
#     return a+b

# print(add(2,3))
# print(add(2,3))
# print(add(2,3))
# print(add(2,3))

#impure function
sum=0
def add(x):
    global sum
    sum=sum+x
    return sum

print(add(5))  #5
print(add(5))  #10
print(add(5))  #15
print(add(5))  #20

# #difference between pure and impure function
# pure                                                           impure
# 1)Always returns the same output for the same input.  May return different output for the same input
# 2)only depends on its input parameter                it can be depends on other parts of the Code
# 3)Easy to test and debug.                            Harder to test and debug
# 4)Does not use or change external variables.         May modify global or non-local variables

#deep copy and shallow copy