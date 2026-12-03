import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host='localhost',
        user='root',
        password='????????',
        database='university_db'

    )

    if connection.is_connected():
     cursor=connection.cursor()

    # Inser one record
    #  query="""INSERT INTO Students
    #           (student_id,student_name,gender,city,dept_id,admission_year)
    #           VALUES (116,'Shubham','Male','Banglore',4,2023)"""
    #  cursor.execute(query)
    #  connection.commit()


    # Parameter values insert
    # query="""INSERT INTO Departments 
    #          (dept_id, dept_name, hod)
    #          VALUES (%s,%s,%s)"""
    # values=(16,"Social Media","Dr.Mahi")
    # cursor.execute(query, values)
    # connection.commit() 



    # Insert multiple records
    # query="""INSERT INTO Students 
    #         (student_id,student_name,gender,city,dept_id,admission_year)
    #         VALUES (%s,%s,%s,%s,%s,%s)"""
    # values= [
    #          (117,"Shruti","Female","Kalyan",2,2024),
    #          (118,"Vineet","Male","Mumbai",5,2023),
    #          (119,"Anushka","Female","Thane",2,2022),
    #          (120,"Rohan","Male","Pune",1,2025),
    # ]
    # cursor.executemany(query, values)
    # connection.commit() 


    # Update record
    # query="UPDATE students SET city ='Pune' WHERE student_id=104"
    # cursor.execute(query)
    # connection.commit()


    # Delete record
    # query="DELETE FROM students WHERE student_id=118"
    # cursor.execute(query)
    # connection.commit()


    # Show table dept
    # cursor.execute("SELECT * FROM Departments")
    # myresult=cursor.fetchall()
    # for data in myresult:
    #     print(data)


    # Show students who have to dept id 4
    #  query=("SELECT * FROM Students WHERE dept_id=4")
    #  cursor.execute(query)
    #  myresult=cursor.fetchall()
    #  for data in myresult:
    #              print(data)


    # Order By
    #  query=("SELECT * FROM Students ORDER BY student_name")
    #  cursor.execute(query)
    #  myresult=cursor.fetchall()
    #  for data in myresult:
    #              print(data)



    # Join
    query=("""select s.student_name,
          c.course_name,
          e.marks
          from Students s
          join Enrollments e
          on s.student_id=e.student_id
          join Courses c
          on c.course_id=e.course_id;"""
          )
    cursor.execute(query)
    myresult=cursor.fetchall()
    for data in myresult:
                print(data)


except Error as e:
    print(f"If error occurs: {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("MySQL connection is closed")