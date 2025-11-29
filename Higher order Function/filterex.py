# l=[1,2,3,4,5]
# even=[]
# for n in l:
#     if n%2==0:
#         even.append(n)
# print(even)  #[2,4]

#1.to fine out even numbers
l=[1,2,3,4,5]
even=list(filter(lambda n: n%2==0,l))
print(even)#[2, 4]

#2.To find out odd numbers--- filter()
l=[1,2,3,4,5]
odd=list(filter(lambda n : n%2!=0,l))
print(odd) #[1,3,5]

#3.To find out positive numbers
num=[34,-67,56,12,-38]
pos=list(filter(lambda n : n>0,num))
print(pos)  #[34,56,12]

#4)To display person who is eleigible for voting or not.  age>18
# person={'john':34,'martin':12,'tiger':56,'scoot':15}
# eligible=dict(filter(lambda t: t[1]>=18,person.items()))
# print(eligible)
# #{'john':34,'tiger':56}

# #5)To display students whose marks is less than 40 ---fail
# students={'pooja':66,'anuja':34,'prachi':36,'nisha':55,'rani':46}
# status=dict(filter(lambda m : m[1]<40,students.items()))
# print(status)#{'anuja': 34, 'prachi': 36}

#6)to filter out name which is present 'i' character
# names={'pooja':66,'anuja':34,'prachi':36,'nisha':55,'rani':46,'amruta':45}
# ichar=dict(filter(lambda ch : 'i' in ch[0],names.items()))
# print(ichar)#{'prachi': 36, 'nisha': 55, 'rani': 46}

#7)to filter out name whose start from 'a' character
# names={'pooja':66,'anuja':34,'prachi':36,'nisha':55,'isha':46,'amruta':45}
# achar=dict(filter(lambda ch:ch[0].startswith('a'),names.items()))
# print(achar)#{'anuja': 34, 'amruta': 45}

#8)to filter out name whose start from vowels-  aeiou
names={'pooja':66,'anuja':34,'prachi':36,'nisha':55,'isha':46,'amruta':45}
vow=dict(filter(lambda ch :ch[0][0] in 'aeiou' ,names.items()))
print(vow)#{'anuja': 34, 'isha': 46, 'amruta': 45}

#9)to display palindrome string
emp=['yash','nitin','bob','anuj','nayan']
palin=list(filter(lambda v:v==v[::-1],emp))
print(palin)#['nitin','bob','nayan']

#10)to display products whose price is greater than 20000 and less than 50000
product={'laptop':45000,'mouse':2000,'mobile':25000,'shirt':1000}
prod = dict(filter(lambda c : c[1] > 20000 and c[1] < 50000 , product.items()))
print(prod)#{'laptop': 45000, 'mobile': 25000}