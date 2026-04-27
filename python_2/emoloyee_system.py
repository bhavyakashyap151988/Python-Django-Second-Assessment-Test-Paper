# -----------------------------------
# Employee Work Analysis System
# -----------------------------------

import copy

employees = []


# -----------------------------------
# Custom Exception
# -----------------------------------
class InvalidHoursException(Exception):
    def __init__(self, hours):
        self.hours = hours
        print(f"Invalid hours value: {hours}")


# -----------------------------------
# Decorator (Auto Logging)
# -----------------------------------
def logger(func):
    def wrapper(*args, **kwargs):
        print(f"\n[LOG] Executing {func.__name__}...")
        return func(*args, **kwargs)
    return wrapper


# -----------------------------------
# Input Validation Functions
# -----------------------------------
def get_valid_name(prompt="Enter Employee Name: "):
    name = input(prompt)

    if not name.isalpha():
        print("Invalid name. Only letters allowed.")
        return None

    return name


def get_valid_hours():
    try:
        hours = float(input("Enter Hours Worked: "))

        if hours < 0:
            raise InvalidHoursException(hours)

        return hours

    except ValueError:
        print("Invalid hours. Must be numeric.")
        return None

    except InvalidHoursException:
        return None


# -----------------------------------
# Add Employee
# -----------------------------------
def add_employee():
    name = get_valid_name()
    if not name:
        return

    department = input("Enter Department: ")
    if not department.isalpha():
        print("Invalid department. Only letters allowed.")
        return

    hours = get_valid_hours()
    if hours is None:
        return

    employee = {
        "name": name,
        "department": department,
        "hours": hours
    }

    employees.append(employee)
    print("Employee added successfully!\n")


# -----------------------------------
# Analysis Functions
# -----------------------------------

@logger
def total_hours_by_department():
    dept_hours = {}

    for emp in employees:
        dept = emp["department"]
        hours = emp["hours"]

        dept_hours[dept] = dept_hours.get(dept, 0) + hours

    print("\n--- Total Hours by Department ---")
    for dept, total in dept_hours.items():
        print(f"{dept}: {total} hours")


def employees_above_hours(limit):
    print(f"\nEmployees who worked more than {limit} hours:")

    found = False
    for emp in employees:
        if emp["hours"] > limit:
            print(emp["name"])
            found = True

    if not found:
        print("No employees found.")


def get_distinct_departments():
    departments = {emp["department"] for emp in employees}

    print("\nDistinct Departments:")
    for dept in departments:
        print(dept)


def display_employees(*args):
    print("\n--- Employee Records ---")

    if not args:
        print("No records found.")
        return

    for emp in args:
        print(f"{emp['name']} | {emp['department']} | {emp['hours']} hours")


# -----------------------------------
# Part 3 Features
# -----------------------------------

# Lazy processing (Generator)
def employee_generator():
    for emp in employees:
        yield emp


def display_employees_lazy():
    print("\n--- Employee Records (Lazy Loading) ---")

    for emp in employee_generator():
        print(f"{emp['name']} | {emp['department']} | {emp['hours']} hours")


# Safe duplication
def get_safe_copy():
    return copy.deepcopy(employees)


def show_safe_copy():
    copied_data = get_safe_copy()

    print("\n--- Safe Copy of Data ---")
    for emp in copied_data:
        print(emp)


# -----------------------------------
# Main Program
# -----------------------------------
def main():
    while True:
        print("\n--- Employee Work Analysis System ---")
        print("1. Add Employee Record")
        print("2. Department-wise Total Hours")
        print("3. Employees Above Given Hours")
        print("4. Show Distinct Departments")
        print("5. Display All Employees")
        print("6. Display Employees (Lazy)")
        print("7. Show Safe Copy of Data")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_employee()

        elif choice == "2":
            total_hours_by_department()

        elif choice == "3":
            try:
                limit = float(input("Enter hour limit: "))
                employees_above_hours(limit)
            except ValueError:
                print("Invalid input.")

        elif choice == "4":
            get_distinct_departments()

        elif choice == "5":
            display_employees(*employees)

        elif choice == "6":
            display_employees_lazy()

        elif choice == "7":
            show_safe_copy()

        elif choice == "8":
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Try again.")


# -----------------------------------
# Entry Point
# -----------------------------------
if __name__ == "__main__":
    main()       
