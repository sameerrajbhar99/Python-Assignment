# Q7. Create a class Person that allows the constructor to work with:
# name only
# name + age 
# name + age + address 
# As direct constructor overloading (multiple constructors) are not allowed but we have to use default
# parameters to simulate constructor overloading.

class Person:
    def __init__(self,name = None,age = None,address = None): #Default Parameters
        self.name = name
        self.age = age
        self.address = address

    def Show(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Address: {self.address}")

person_1 = Person("sameer")
person_2 = Person("aman",18)
person_3 = Person("Rahul",21,"Mumbai")

person_1.Show()
person_2.Show()
person_3.Show()