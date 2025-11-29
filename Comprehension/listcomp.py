#To display square of all elements
# l=[1,2,3,4,5]
# sq=[]
# for i in l:
#     sq.append(i**2)  #i*i
# print(sq)#[1, 4, 9, 16, 25]

#List comprehension-
#1.To display square of all elements
# syntax-  varname=[expression for var in sq]
l=[1,2,3,4,5]
square=[i**2 for i in l]
print(square)

# 2.To find out length of every string
names=['kaif','aryan','subhod','kaushal']
length_st=[len(i) for i in names]
print(length_st)#[4, 5, 6, 7]

#3.To convert string into uppercase
names=['kaif','aryan','subhod','kaushal']
upr=[i.upper() for i in names]
print(upr)#['KAIF', 'ARYAN', 'SUBHOD', 'KAUSHAL']

#4.To print reverse string
names=['kaif','aryan','subhod','kaushal']
reve=[i[::-1] for i in names]
print(reve)
# r=[list(reversed("".join(i))) for i in names]
# print(r)
reve = [''.join(reversed(i)) for i in names]
print(reve)


# Exercise 1 - rewrite the above example code using list comprehension syntax.
 # a variable named Lowecase_fruits to hold the output of the list comprehension.
 #Output should be ['MANGO', 'KIWI', etc...]
fruits=['MANGO','KIWI','BANANA','APPLE']
lc=[i.lower() for i in fruits]
print('Lower case - ',lc)

# Exercise 2 - create a variable named capitalized_fruits and use list 
# comprehension syntax to produce output like ['Mango', 'Kiwi', 'Strawberry', etc...]
fruits=['MANGO','KIWI','BANANA','APPLE']
ca=[i.capitalize() for i in fruits]
print(ca)#['Mango', 'Kiwi', 'Banana', 'Apple']

#1.display even numbers
# l=[1,2,3,4,5,6,7,8]
# even=[]
# for i in l:
#     if i%2==0:
#       even.append(i)
# print(even)#[2,4,6,8]

#syntax-
# var_name=[expression for var in sq if condition]
l=[1,2,3,4,5,6,7,8]
even=[num for num  in l if num%2==0]
print(even)

#2.To display positive numbers
numbers=[23,-89,45,-23,77]
positive=[i for i in numbers if i>0]
print(positive)#[23, 45, 77]

negative=[i for i in numbers if i<0 and i%2==0]
print(negative)#[-89, -23]

#3.To display string whose  starts with vowels-   aeiou
names=['kaif','aryan','subhod','kaushal','om','isha']
vowel=[i for i in names if i[0] in 'aeiou']
print(vowel)#['aryan', 'om', 'isha']


#4.To display digits only
str="admin123"
dg=[i for i in str if i.isdigit()]
print(dg)#['1', '2', '3']
