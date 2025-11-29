#even no -square and odd no-cube
l=[1,2,3,4,5]
even=[]
odd=[]
for i in l:
    if i%2==0:
        even.append(i**2)
    else:
        odd.append(i**3)
print(even)
print(odd)

#syntax-
# var_name=[exp1 if cond else exp2 for var in seq]
l=[1,2,3,4,5]
sq=[i**2 if i%2==0 else i**3 for i in l]
print(sq)