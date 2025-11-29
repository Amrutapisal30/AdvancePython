# f=open("tka.txt","r")
# data=f.read()
# print(data)

# f=open("C:\\Users\\java by kiran\\Desktop\\Python batches\\1281_python\\Advance python\\FileHandling\\tka.txt","r")
# data=f.read()
# print(data)
 
#3 ways to read a file
#1)Normal ways
# f=open("tka.txt","r")
# for data in f:
#    print(data)

#2)using try and except block
try:
    f=open("ka.txt","r")
    data=f.read()
    print(data)
except FileNotFoundError:
   print("file not found")

#3)with statement
# with open("tka.txt","r") as f:
#     data=f.read()
#     print(data)


