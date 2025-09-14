# Employee Management System

# List to store employee records
employees = []

# Function to display the menu
def display_menu():
    print("\n--- Employee Management System ---")
    print("1. Add New Employee")
    print("2. View All Employees")
    print("3. Search Employee by ID")
    print("4. Update Employee Details")
    print("5. Delete Employee")
    print("6. Exit")
    print("----------------------------------")

# Function to check if an ID already exists
def id_exists(emp_id):
    for emp in employees:
        if emp['id'] == emp_id:
            return True
    return False

# Function to get an integer input with validation
def get_int_input(prompt):
    while True:
        try:
            value = int(input(prompt))
            return value
        except ValueError:
            print("Please enter a valid number!")

# Function to get a float input with validation
def get_float_input(prompt):
    while True:
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print("Please enter a valid salary!")

# 1. Add New Employee
def add_employee():
    emp_id = get_int_input("Enter employee ID: ")
    if id_exists(emp_id):
        print("This ID already exists! Please try again with a different ID.")
        return
    name = input("Enter employee name: ")
    department = input("Enter department: ")
    salary = get_float_input("Enter salary: ")
    
    employee = {
        'id': emp_id,
        'name': name,
        'department': department,
        'salary': salary
    }
    employees.append(employee)
    print("Employee added successfully!")

# 2. View All Employees
def view_employees():
    if not employees:
        print("The employee database is empty.")
        return
    print("\nEmployee List:")
    for emp in employees:
        print(f"ID: {emp['id']}, Name: {emp['name']}, Department: {emp['department']}, Salary: {emp['salary']}")

# 3. Search Employee by ID
def search_employee():
    emp_id = get_int_input("Enter employee ID to search: ")
    for emp in employees:
        if emp['id'] == emp_id:
            print(f"Employee found: ID: {emp['id']}, Name: {emp['name']}, Department: {emp['department']}, Salary: {emp['salary']}")
            return
    print("Employee not found.")

# 4. Update Employee Details
def update_employee():
    emp_id = get_int_input("Enter employee ID to update: ")
    for emp in employees:
        if emp['id'] == emp_id:
            print("Enter new details (leave blank to keep current value):")
            new_name = input(f"New name [{emp['name']}]: ")
            new_department = input(f"New department [{emp['department']}]: ")
            salary_input = input(f"New salary [{emp['salary']}]: ")

            if new_name.strip():
                emp['name'] = new_name
            if new_department.strip():
                emp['department'] = new_department
            if salary_input.strip():
                try:
                    emp['salary'] = float(salary_input)
                except ValueError:
                    print("Invalid salary input. Keeping previous salary.")

            print("Employee details updated successfully!")
            return
    print("Employee not found.")

# 5. Delete Employee
def delete_employee():
    emp_id = get_int_input("Enter employee ID to delete: ")
    for i, emp in enumerate(employees):
        if emp['id'] == emp_id:
            del employees[i]
            print("Employee deleted successfully!")
            return
    print("Employee not found.")

# Main program loop
def main():
    while True:
        display_menu()
        choice = input("Enter your choice: ")
        
        if choice == '1':
            add_employee()
        elif choice == '2':
            view_employees()
        elif choice == '3':
            search_employee()
        elif choice == '4':
            update_employee()
        elif choice == '5':
            delete_employee()
        elif choice == '6':
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please select a valid option.")

# Start the program
if __name__ == "__main__":
    main()

