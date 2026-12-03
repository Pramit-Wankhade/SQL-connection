import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host='localhost',
        user='root',
        password='???????',
        database='employeeDB'

    )
    if connection.is_connected():
        cursor = connection.cursor()

        # Insert 1 record
        # insert_query = """INSERT INTO Employees 
        #                   (FirstName, LastName, Email, Salary, Gender, DepartmentID) 
        #                   VALUES ('Atharv','Waghmare','At@gmail.com',20000,'M', 1)"""
        # cursor.execute(insert_query)
        # connection.commit()


        # Parameter values insert
        # insert_query="""INSERT INTO Departments 
        #                 (DepartmentID, DepartmentName, Location)
        #                 VALUES (%s,%s,%s)"""
        # values=(7,"Comp","Delhi")
        # cursor.execute(insert_query, values)
        # connection.commit() 



        # Insert multiple records
        # insert_query="""INSERT INTO Departments 
        #                         (DepartmentID, DepartmentName, Location)
        #                         VALUES (%s,%s,%s)"""
        # values= [
        #          (8,"Social Media","Mumbai"),
        #          (9,"PR","Pune"),
        #          (10,"NGO","Banglore"),
        #          (11,"Data Science","Mumbai")
        # ]
        # cursor.executemany(insert_query, values)
        # connection.commit() 


        # Update record
        # query="UPDATE employees SET LastName ='Sharma' WHERE FirstName='Atharv'"
        # cursor.execute(query)
        # connection.commit()



        # Delete record
        # parent_query="DELETE FROM Employee_Project WHERE EmployeeID=1"
        # cursor.execute(parent_query)
        # connection.commit()
        # query="DELETE FROM employees WHERE FirstName='Rahul'"
        # cursor.execute(query)
        # connection.commit()



        # Show table dept
        # cursor.execute("SELECT * FROM Departments")
        # myresult=cursor.fetchall()
        # for data in myresult:
        #     print(data)

        # Show dept where location i delhi
        # query=("SELECT * FROM Departments WHERE Location = 'Delhi'")
        # cursor.execute(query)
        # myresult=cursor.fetchall()
        # for data in myresult:
        #             print(data)

        # Order By
        # query=("SELECT * FROM Employees ORDER BY FirstName")
        # cursor.execute(query)
        # myresult=cursor.fetchall()
        # for data in myresult:
        #             print(data)
        

        # Join
        query=("""select e.EmployeeID,
               e.FirstName,
               e.LastName,
               p.ProjectName
               from Employees e
               join Employee_Project ep
               on e.EmployeeID=ep.EmployeeID
               join Projects p
               on ep.ProjectID=p.ProjectID;"""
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