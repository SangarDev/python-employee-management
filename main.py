from employee_manager import (
    add_employee,
    view_employees,
    update_employee,
    delete_employee
)


def menu():
    print("=== Employee Management System ===")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Update Employee")
    print("4. Delete Employee")
    print("5. Exit")


while True:
    menu()
    choice = input("Choose an option (1-5): ")

    if choice == "1":
        add_employee()
    elif choice == "2":
        view_employees()
    elif choice == "3":
        update_employee()
    elif choice == "4":
        delete_employee()
    elif choice == "5":
        print("Exiting application.")
        break
    else:
        print("Invalid choice. Please try again.\n")
