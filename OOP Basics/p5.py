class Employee:
    def __init__(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary

    def calculate_salary(self):
        hra = self.salary * 0.20 
        da = self.salary * 0.10
        gross_salary = self.salary + hra + da
        pf = gross_salary * 0.12
        net_salary = gross_salary - pf
        
        return hra, da, gross_salary, pf, net_salary
    def display_salary_details(self):
        hra, da, gross_salary, pf, net_salary = self.calculate_salary()
        print("Employee ID: ", self.emp_id)
        print("Employee Name: ", self.name)
        print("Basic Salary: ₹", self.salary)
        print("House Rent Allowance: ₹", hra)
        print("Dearness Allowance: ₹", da)
        print("Gross Salary: ₹", gross_salary)
        print("Provident Fund: ₹", pf)
        print("Net Salary: ₹", net_salary)
        
emp = Employee(101, "Krishna", 50000)
emp.display_salary_details()