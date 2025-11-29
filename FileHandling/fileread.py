# f=open("hello.txt","r")
# data=f.read()
# print(data)

# 3 ways to read a file
#1.Using for loop
# f=open("hello.txt","r")
# for data in f:
#     print(data)

#2.using try and except block
# try:
#    f=open("fir.txt","r")
#    data=f.read() 
#    print(data)
# except FileNotFoundError as e:
#     print("File Not found error")

#3.with statement
# with open("first.txt","r") as f:
#     data=f.read()
#     print(data)

#1.To count no of characters
f=open("good.txt","r")
data=f.read()
count=0
for i in data:
    if i.isalnum():
        count=count+1
print("no of character=",count)

#2.To count no of digits
f = open('good.txt', 'r')
data = f.read()
count = 0
for i in data:
    if i.isdigit():
        count = count+1
print("No. of digits :", count)

#3.To count no of lines
f=open("good.txt","r")
data=f.read()
count=0
for i in data:
    if i =="\n":
        count+=1
print("total no of lines = ",count)

# #4.To count no of words
with open("hello.txt", "r") as f:
    text = f.read()
words = text.split()
print(words)#['good', 'Morning123', 'welcome', 'bye']
print("Number of words:", len(words))


