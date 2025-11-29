#Counter dict subclass for counting hashable objects
from collections import Counter
myList=[1,2,3,4,5,2,1,3,2]
data=Counter(myList)
print(data)
#op-{1:2,2:3,3:2,4:1,5:1}

# d={}
# d['rollno']=1
# d['name']='john'
# d['age']=45
# print(d)#{'rollno': 1, 'name': ('john',), 'age': 45}
# d={}
# d[1]=10
# d[2]=20
# d[3]       #KeyError: 3
# print(d) #{1:10,2:20,3:}

# import collections
# d=collections.defaultdict(int)
# d[1]=10
# d[2]=30
# d[3]
# print(d)#defaultdict(<class 'int'>, {1: 10, 2: 30, 3: 0})

# class Student:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age

# s1=Student("kunal",34)
# print(s1.name) #kunal
# s1.name="Rajesh" #modify
# print(s1.name)

import collections
Student=collections.namedtuple('Student',['name','age'])
s1=Student('rahul',23)#object1
s2=Student('rajesh',25)#object2
print(s1.name)#rahul
print(s2.age)#25
#s1.age=27  #   AttributeError: can't set attribute

#deque()
import collections
l=[11,22,33,44]
deque=collections.deque(l)
#adding
deque.append(55)
print(deque) #deque([11, 22, 33, 44, 55])
deque.appendleft(1)
print(deque) #deque([1, 11, 22, 33, 44, 55])

#poping 
deque.pop()
print(deque) #deque([1, 11, 22, 33, 44])
deque.popleft()
print(deque)#deque([11, 22, 33, 44])

#zip()
roll=[1,2,3]
name=["jay","veeru","gabber"]
zo=zip(roll,name)
print(zo)
#print(dict(zo))#{1: 'jay', 2: 'veeru', 3: 'gabber'}
print(list(zo))#[(1, 'jay'), (2, 'veeru'), (3, 'gabber')]




