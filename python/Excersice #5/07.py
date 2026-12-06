# Exercise 7: Employee and Manager
# Make a class Employee with name , basic_salary , salary() and show() . Make
# Manager inherit from Employee , add a bonus , and override salary() so it adds the
# bonus. Do not write show() again in Manager.


class Employee:
    def __init__(self, name, basic_salary): 
        self.name = name
        self.basic_salary = basic_salary
    def salary(self):
        return self.basic_salary
    def show(self):
        print(f"{self.name}: Rs. {self.salary()}")


class Manager(Employee):
    def __init__(self, name, basic_salary, bonus):
        super().__init__(name, basic_salary) 
        self.bonus = bonus
    def salary(self): 
        return super().salary() + self.bonus


e = Employee("Usman", 60000)
m = Manager("Ayesha", 90000, 25000)
e.show() 
m.show() 
