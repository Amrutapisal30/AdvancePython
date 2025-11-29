 #pip install mysql-connector-python

import mysql.connector
dbconnect=mysql.connector.connect(
    user='root',
    password='root123',
    host='localhost',
    port=3306,
    database='1281db',
)
print("connection successfully")
mycursor=dbconnect.cursor()
# mycursor.execute("create table student_info(id int,name varchar(20),marks int,
#    inst_name varchar(20),course varchar(20))")
# dbconnect.commit()
# print("table created successfully...")
def insert_record(id,name,marks,inst_name,course):
    sql="insert into student_info values(%s,%s,%s,%s,%s)"
    v=(id,name,marks,inst_name,course)
    mycursor.execute(sql,v)
    dbconnect.commit()
    print("record inserted successfully...")

def display():
    sql="select *from student_info"
    mycursor.execute(sql)
    print("id name  marks   inst_name   course")
    for r in mycursor:
        print(f"{r[0]} {r[1]}  {r[2]}  {r[3]}   {r[4]}")

def update_record(id,course):
    sql="update student_info set course=%s where id=%s"#update student_info set course="testing" where id=1
    v=(course,id)
    mycursor.execute(sql,v)
    dbconnect.commit()
    print("record updated successfully... ")

def delete_record(id):
    sql="delete from student_info where id=%s"
    v=(id,)
    mycursor.execute(sql,v)
    dbconnect.commit()
    print("record deleted successfully....")

while True:
    print("""1.Insert records
          2.Display Records
          3.Update Records
          4.Delete Records 
          5.exit""")

    ch=int(input("Enter your choice="))
    if ch==1:
      id=int(input("Enter id= "))
      name=input("Enter name= ")
      marks=int(input("Enter marks="))
      inst_name=input("Enter institute name= ")
      course=input("Enter course=")
      insert_record(id,name,marks,inst_name,course)
    
    elif ch==2:
        display()

    elif ch==3:
       id=int(input("Enter id= ")) #1
       course=input("Enter course=")#testing
       update_record(id,course)
    
    elif ch==4:
        id=int(input("Enter id= ")) #1
        delete_record(id)
    elif ch==5:
        break
    else:
        print("Invalid choice")

