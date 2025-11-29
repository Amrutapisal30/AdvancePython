import mysql.connector
dbconnect=mysql.connector.connect(
   user='root',
    password='root123',
    host='localhost',
    port=3306,
    database='1281db'
)
mycursor=dbconnect.cursor()
print("connection successfully..")
mycursor.execute("select *from product")

print("Id   Name  Qty  Price")
for row in mycursor:
    print(f"{row[0]}   {row[1]}   {row[2]}   {row[3]}")

mycursor.execute("select *from product where id=1")
print("Id   Name  Qty  Price")
for row in mycursor:
    print(f"{row[0]}   {row[1]}   {row[2]}   {row[3]}")