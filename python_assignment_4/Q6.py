# Create an abstract class Employee with an abstract method calculate_salary().
# Create subclasses Intern, FullTimeEmployee, and ContractEmployee that implement the method differently

from abc import ABC, abstractmethod

class Employee(ABC):  #parentClass
    @abstractmethod
    def calculate_salary():
        pass
#subclasses
class Intern(Employee): 
    def calculate_salary(self):
        return 1500  #fixed salary

class FullTimeEmployee(Employee):
    def calculate_salary(self):
        salary = 35_000
        bonus = 5_000
        return salary + bonus #salary with bonus

class ContractEmployee(Employee):
    def __init__(self,working_hour,per_hour):
        self.working_hour = working_hour
        self.per_hour = per_hour
    
    def calculate_salary(self):
        return self.working_hour * self.per_hour  #according per to hour salary 

EMP = Intern()
print(EMP.calculate_salary())

EMP = FullTimeEmployee()
print(EMP.calculate_salary())

EMP = ContractEmployee(8,1000)
print(EMP.calculate_salary())