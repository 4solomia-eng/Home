class Employee:
    def __init__(self, name, salary, position):
        self.name = name
        self.salary = salary
        self.position = position


emp_1 = Employee("Anna", "Manager", 30000)
emp_2 = Employee("Oleh", "Developer", 40000)
emp_3 = Employee("Ira", "Designer", 28000)
emp_4 = Employee("Dmytro", "Tester", 25000)
emp_5 = Employee("Sofia", "HR", 27000)
emp_6 = Employee("Maksym", "System Administrator", 35000)
emp_7 = Employee("Olena", "Accountant", 32000)
emp_8 = Employee("Andrii", "Data Analyst", 38000)
emp_9 = Employee("Kateryna", "Marketing Specialist", 29000)
emp_10 = Employee("Roman", "Project Manager", 45000)
class Department:
    def __init__(self, department):
        self.department = department
        self.employees = []
    # dep_name = input("Enter name department: ")

    def add_employee(self, employee):
        self.employees.append(employee)
        print(f"Employee {self.employees} added to {self.department}")

    def remove_employee(self, employee):
        for name in self.employees:
            if employee.name == name:
                self.employees.remove(employee)
                print(f"Employee {name} removed from {self.department}")
                return
            else:
                for employee in self.employees:
                    print(f"Employee {self.employees} not in {self.department}")

    def total_salary(self):
        total__salary = 0
        for employee in self.employees:
           total__salary += employee.salary
        return total__salary

    # print(department)
    def print_employees(self):
        for employee in self.employees:
           print("Employees: "
                 f"{employee.name} - {self.position}, salary: {self.salary}")

dep_name = input("Enter department name: ")
dep = Department(dep_name)


while True:
    print("\nChoose action:")
    print("1 - Add employee")
    print("2 - Remove employee")
    print("Finish")

    choice = input("Your choice: ")

    if choice == "1":
        name = input("Choose employee to add: ")
        dep.add_employee(name)

    elif choice == "2":
        nname = input("Enter employee name to remove: ")
        dep.remove_employee(nname)

    elif choice == "Finish":
        print(dep_name)
        print("Total salary:", dep.total_salary())
        print(dep.print_employees())
        print("Goodbye!")

    else:
        print("Invalid action")


