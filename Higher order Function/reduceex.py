#to calculate sum of all elements
# l=[1,2,3,4,5]  #1+2+3+4+5
# sum=0
# for i in l:
#     sum=sum+i
# print(sum) #15

#reduce-  reduce(lambda,iterable)
from functools import reduce
l=[1,2,3,4,5]
sum= reduce(lambda x,y:x+y,l)
print(sum)

#to multiply all elements-
l=[1,2,3,4,5]
mul = 1
for i in l :
    mul = mul*i
print(mul)   


mul =reduce(lambda x,y : x*y, l)
print(mul)