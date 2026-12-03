import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host ="localhost",
        user = "root",
        password ="swaroop06",
        database = "EmployeeDb"   
    )

    if connection.is_connected():
        #print("database connected sucessfully")
        cursor = connection.cursor()
        #insert_query = """
        #INSERT INTO Employees
        #(FirstName, LastName, Email, Salary, Gender, DepartmentID)
        #ALUES ('virat', 'kohli', 'virat@gmail.com', 2000, 'M', 1)
        insert_query = """
        # INSERT INTO departments
        #     (DepartmentName, Location)
        #     VALUES ('Sales', 'New York')
        # """
        # cursor.execute(insert_query)
        # connection.commit()

        # print("Department inserted succesfully")

        # query = "update employees set lastname = 'sharma' where firstname = 'virat'"
        # cursor.execute(query)
        # connection.commit()

        # # -----delete row ----
        # parent_query = "DELETE from Employee_Project where EmployeeID  = 1"
        # cursor.execute(parent_query)
        # connection.commit()

        
        # query = "DELETE from employees where EmployeeID  = 1"
        # cursor.execute(query)
        # connection.commit()
        # print("record deleted successfully")

    #######fetch All#######
    # cursor.execute("SELECT * FROM departments")
    # myresult = cursor.fetchall()
    # for row in myresult:
    #     print(row)


    # cursor.execute("select * from departments where location = 'chennai'")
    # result = cursor.fetchall()
    # for data in result:
    #     print(data)

    # cursor.execute("SELECT * FROM employees ORDER BY FirstName ASC")
    # result = cursor.fetchall()
    # for data in result:
    #     print(data)


        query = """
    SELECT e.EmployeeID, e.FirstName, e.LastName, e.Salary, d.DepartmentName, d.Location
    FROM employees e
    INNER JOIN departments d ON e.DepartmentID = d.DepartmentID
    ORDER BY e.FirstName ASC
    """
    cursor.execute(query)
    result = cursor.fetchall()
    for data in result:
        print(data)



except Error as e :
    print(f"Error occurred - {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("database connection closed")