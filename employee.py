HEAD
# Employee Record Management System
# Main branch update
employees = []

def add_employee():
    emp_id = input("Enter Employee ID: ")
    name = input("Enter Name: ")
    department = input("Enter Department: ")
    salary = float(input("Enter Salary: "))

    employees.append({
        "id": emp_id,
        "name": name,
        "department": department,
        "salary": salary
    })
    print("Employee added successfully!")

def update_salary():
    emp_id = input("Enter Employee ID: ")

    for emp in employees:
        if emp["id"] == emp_id:
            new_salary = float(input("Enter updated salary: "))
            if new_salary <= 0:
                print("Salary must be greater than zero!")
                return

            emp["salary"] = new_salary
            print("Salary updated successfully!")
            return

    print("Employee not found!")

def display_all():
    for emp in employees:
        print(emp)

while True:
    print("\n1. Add Employee")
    print("2. Update Salary")
    print("3. Display Employees")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_employee()
    elif choice == "2":
        update_salary()
    elif choice == "3":
        display_all()
    elif choice == "4":
        break
    else:
        print("Invalid choice")
03081b5 (Add employee salary update feature)
