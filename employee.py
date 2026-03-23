# Your code here
class Employee:
    def __init__(self, name, emp_id, salary, department):
        self.name = name
        self.emp_id=emp_id
        self.salary=salary
        self.department=department
    def get_details(self):
        return f"[{self.emp_id}] {self.name} | {self.department} | ₹{self.salary}"
    def give_raise(self, amount):
        if amount > 0:
            self.salary+=amount
    def calculate_bonus(self):
        return 0.1*self.salary
class Manager(Employee):
    def __init__(self, name, emp_id, salary, department, team_size):
        super().__init__(name, emp_id, salary, department)
        self.team_size=team_size
    def calculate_bonus(self):
        return 0.2*self.salary
    def approve_leave(self, emp_name):
        print(f"{self.name} approved leave for {emp_name}")
class Intern(Employee):
    def __init__(self, name, emp_id, salary, department, mentor):
        super().__init__(name, emp_id, salary, department)
        self.mentor=mentor
    def calculate_bonus(self):
        return 0.05*self.salary
    def get_mentor(self):
        print(f"{self.name} mentor is {self.mentor}")

emp1 = Employee("Rahul", "E001", 50000, "Engineering")
emp2 = Manager("Priya", "M001", 90000, "Engineering", 5)
emp3 = Intern("Amit", "I001", 20000, "Engineering", "Priya")
emp4 = Employee("Sneha", "E002", 40000, "HR")
emp5 = Manager("Kiran", "M002", 80000, "HR", 3)

employees = [emp1, emp2, emp3, emp4, emp5]

for emp in employees:
    print(f"{emp.get_details()} → Bonus: ₹{emp.calculate_bonus()}")
