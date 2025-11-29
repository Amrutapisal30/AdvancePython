#1)to print  square of  1 to 5 numbers
# l=[1,2,3,4,5]
# d={}
# for i in l:
#     d[i]=i**2
# print(d)#{1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# #using dictionary comprehension
# # syntax=var_name={key:value for var in seq}
# l=[1,2,3,4,5]
# sequare={i :i**2 for i in l}
# print(sequare)

#2)To increse student marks by 5
students={'john':45,'blake':60,'martin':67,'tiger':30}
inc={name : marks+5 for name,marks in students.items()}
print(inc)#{'john': 50, 'blake': 65, 'martin': 72, 'tiger': 35}

#3)to display students whose marks is greater than 50 
grt={name:marks for name,marks in students.items() if marks>=50}
print(grt)#{'blake': 60, 'martin': 67}

#4)To display person who is eligible for voting
person={'pooja':14,'anuja':56,'nisha':12,'rani':34}
voting={name:age for name,age in person.items() if age>=18}
print(voting)#{'anuja': 56, 'rani': 34}

#5)To display product having price 10000 to 20000.
product={'laptop':55000,'shirts':800,'Tv':18000,'mobile':19000}
p={name:price for name,price in product.items() if price>=10000 and price<=20000}
print(p)#{'Tv': 18000, 'mobile': 19000}


#6)to display student status pass or fail
students={'john':45,'blake':60,'martin':37,'tiger':30,'joe':56}
status=['pass' if marks>=40 else 'fail' for marks in students.values()]
print(status)#['pass', 'pass', 'fail', 'fail', 'pass']

#7)To display person who is eligible for voting or not
person={'pooja':14,'anuja':56,'nisha':12,'rani':34}
voting=['eligible' if age>=18 else 'not eligible' for age in person.values()]
print(voting)#['not eligible', 'eligible', 'not eligible', 'eligible']



