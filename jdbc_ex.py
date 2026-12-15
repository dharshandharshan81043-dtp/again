import mysql.connector
con=mysql.connector.connect(host="localhost",user="root",password="7200816593@DT",database="jdbc_python")
cur=con.cursor()
cur.execute("create table if not exists student(id int primary key,name varchar(20),age int,city varchar(20))")
cur.execute("insert into student values(1,'Ravi',20,'Delhi')")
cur.execute("insert into student values(2,'Ramesh',21,'Mumbai')")
cur.execute("insert into student values(3,'Suresh',22,'Chennai')")  
con.commit()
cur.execute("select * from student")

r=cur.fetchall()
for _ in r:
    print(_)