
import mysql.connector

# Database Connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="nishath@maha17",
    database="employee_db"
)

cursor = db.cursor()

if db.is_connected():
    print("Database connected successfully!")


# Employee Management System

while True:

    print("\n===== EMPLOYEE MANAGEMENT SYSTEM =====")
    print("1. Insert Employee")
    print("2. Display Employees")
    print("3. Update Employee")
    print("4. Delete Employee")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    # CREATE - Insert Employee
    if choice == 1:

        emp_id = int(input("Enter Employee ID: "))
        name = input("Enter Employee Name: ")
        age = int(input("Enter Employee Age: "))
        department = input("Enter Department: ")
        salary = float(input("Enter Salary: "))
        designation = input("Enter Designation: ")

        sql = "INSERT INTO employees
        (id, name, age, department, salary, designation)
        VALUES (%s, %s, %s, %s, %s, %s)"

        values = (emp_id, name, age, department, salary, designation)

        cursor.execute(sql, values)
        db.commit()

        print("Employee inserted successfully!")


    # READ - Display Employees
    elif choice == 2:

        cursor.execute("SELECT * FROM employees")

        result = cursor.fetchall()

        if result:
            print("\n===== EMPLOYEE DETAILS =====")

            for row in result:
                print("ID:", row[0])
                print("Name:", row[1])
                print("Age:", row[2])
                print("Department:", row[3])
                print("Salary:", row[4])
                print("Designation:", row[5])
                print("---------------------------")

        else:
            print("No employee records found!")


    # UPDATE - Update Employee
    elif choice == 3:

        emp_id = int(input("Enter Employee ID to update: "))

        salary = float(input("Enter New Salary: "))

        sql = "UPDATE employees SET salary = %s WHERE id = %s"

        values = (salary, emp_id)

        cursor.execute(sql, values)
        db.commit()

        if cursor.rowcount > 0:
            print("Employee updated successfully!")
        else:
            print("Employee ID not found!")


    # DELETE - Delete Employee
    elif choice == 4:

        emp_id = int(input("Enter Employee ID to delete: "))

        sql = "DELETE FROM employees WHERE id = %s"

        values = (emp_id,)

        cursor.execute(sql, values)
        db.commit()

        if cursor.rowcount > 0:
            print("Employee deleted successfully!")
        else:
            print("Employee ID not found!")


    # EXIT
    elif choice == 5:

        print("Thank you for using Employee Management System!")

        break


    else:
        print("Invalid choice! Please select 1 to 5.")


# Close Database Connection
cursor.close()
db.close()

print("Database connection closed!")
