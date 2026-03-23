# Demonstrating super() in Python inheritance

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        print(f"[Person] Initialized: {self.name}, {self.age} years old")

    def display(self):
        print(f"Name: {self.name}, Age: {self.age}")


# Single inheritance example
class Employee(Person):
    def __init__(self, name, age, employee_id):
        # Call the parent class constructor using super()
        super().__init__(name, age)
        self.employee_id = employee_id
        print(f"[Employee] Initialized: ID {self.employee_id}")

    def display(self):
        # Extend the parent display method
        super().display()
        print(f"Employee ID: {self.employee_id}")


# Multiple inheritance example
class Department:
    def __init__(self, dept_name):
        self.dept_name = dept_name
        print(f"[Department] Initialized: {self.dept_name}")

    def display(self):
        print(f"Department: {self.dept_name}")


class Manager(Employee, Department):
    def __init__(self, name, age, employee_id, dept_name):
        # super() will follow MRO (Method Resolution Order)
        super().__init__(name, age, employee_id)
        Department.__init__(self, dept_name)  # Explicit call for second parent

    def display(self):
        super().display()  # Calls Employee.display(), which calls Person.display()
        Department.display(self)  # Explicitly call Department's display



