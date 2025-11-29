# l=[1,2,3,4,5]
# sq=[]
# for i in l:
#     sq.append(i**2)
# print(sq)#[1, 4, 9, 16, 25]

#using map() function
l=[1,2,3,4,5]
sq=list(map(lambda s : s**2,l))
print(sq)#[1, 4, 9, 16, 25]

#2.To display  cube of 1 to 5 numbers
l=[1,2,3,4,5]
cube=list(map(lambda s:s**3,l))
print(cube)#[1, 8, 27, 64, 125]

#3.To convert name to uppercase
name=["john","blake","martin","tiger"]
up=list(map(lambda n : n.upper(),name))
print(up)#['JOHN', 'BLAKE', 'MARTIN', 'TIGER']

#4.To calculate length of string
length=list(map(lambda n:len(n),name))
print(length)#[4, 5, 6, 5]

#5.To increase marks by 5
marks=[35,67,80,56,65]
inc=list(map(lambda m : m+5,marks))
print(inc)#[40, 72, 85, 61, 70]

#6.To increase salary by 10000
emp={"john":34000,"blake":50000,"martin":67000,"tiger":23000}
increase=list(map(lambda s: s+10000,emp.values()))
print(increase)#[44000, 60000, 77000, 33000]

#{"john":44000,"blake":60000,"martin":77000,"tiger":33000}
inc1=dict(map(lambda s : (s[0],s[1]+10000),emp.items()))
print(inc1)#{'john': 44000, 'blake': 60000, 'martin': 77000, 'tiger': 33000}

#7.to decrease marks by 5
student={"john":45,"blake":50,"martin":67,"tiger":88}
desc=dict(map(lambda m :(m[0],m[1]-5),student.items()))
print(desc)#{'john': 40, 'blake': 45, 'martin': 62, 'tiger': 83}

#8.to discount product price by 25%
product={"mobile":25000,"laptop":56000,"tv":45000,"ac":23000}
discount=dict(map(lambda p: (p[0],p[1]-p[1]*25/100),product.items()))
print(discount)#{'mobile': 18750.0, 'laptop': 42000.0, 'tv': 33750.0, 'ac': 17250.0}