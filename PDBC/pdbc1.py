 #pip install mysql-connector-python
import mysql.connector
#connect method gives MySQLConnection object and then we create reference to it
#reference=object
#dbconnection==>[cursor()] MySQL connection object
dbconnect=mysql.connector.connect(
    user='root',
    password='root123',
    host='localhost',
    port=3306,
    database='1281db'
)
print("Connection successfully...")
#cursor()- gives cursor object which is used to execute SQL queries
mycursor=dbconnect.cursor()
# mycursor.execute("create table product(id int,name varchar(20),qty int,price int)")
# dbconnect.commit()
# print("table created successfully....")

#insert record
# mycursor.execute("insert into product values(1,'Laptop',15,50000)")
# dbconnect.commit()
# print("record inserted successfully...")

#multiple record inserted
# mycursor.execute("insert into product values(2,'Mobile',10,20000),(3,'TV',5,34000)")
# dbconnect.commit()
# print("record inserted successfully...")

#delete records-
# mycursor.execute("delete from product where id=3")
# dbconnect.commit()
# print("record deleted successfully...")

#update record-
mycursor.execute("update product set qty=20 where id=1")
dbconnect.commit()
print("record updated successfully...")