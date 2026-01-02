import json
import os

DATA_FILE = "data.json"


def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)


def add_employee():
    employees = load_data()
    emp_id = input("Enter Employee ID: ")
    name = input("Enter Name: ")
    role = input("Enter Role: ")
    salary = input("Enter Salary: ")

    employee = {
        "id": emp_id,
        "name": name,
        "role": role,
        "salary": salary
    }

    employees.append(employee)
    save_data(employees)
    print("Employee added successfully.\n")


def view_employees():
    employees = load_data()
    if not employees:
        print("No employees found.\n")
        return

    for emp in employees:
        print(f"ID: {emp['id']}, Name: {emp['name']}, Role: {emp['role']}, Salary: {emp['salary']}")
    print()


def update_employee():
    employees = load_data()
    emp_id = input("Enter Employee ID to update: ")

    for emp in employees:
        if emp["id"] == emp_id:
            emp["name"] = input("Enter new name: ")
            emp["role"] = input("Enter new role: ")
            emp["salary"] = input("Enter new salary: ")
            save_data(employees)
            print("Employee updated successfully.\n")
            return

    print("Employee not found.\n")


def delete_employee():
    employees = load_data()
    emp_id = input("Enter Employee ID to delete: ")

    new_employees = [emp for emp in employees if emp["id"] != emp_id]

    if len(new_employees) == len(employees):
        print("Employee not found.\n")
    else:
        save_data(new_employees)
        print("Employee deleted successfully.\n")
