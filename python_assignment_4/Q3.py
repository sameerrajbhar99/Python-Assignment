# Q3. Create a class Student with private attributes _name,_roll_no,and _marks.
# Provide getter and setter methodes with validation (e.g., marks cannot be negative,
# roll number has to be between 1 & 100 and name cannot be empty).

class Student:
    def __init__(self,name,roll_no,marks):
        self.__name = name
        self.__roll_no = roll_no
        self.__marks = marks

    #getter method
    def get_name(self):
        return self.__name
    
    def get_roll_no(self):
        return self.__roll_no
    
    def get_marks(self):
        return self.__marks
    

    #setter method
    def set_name(self,new_name):
        if new_name == "":
            print("name cannot be empty")
        else:
            self.__name = new_name
            print("name added")

    def set_roll_no(self,new_roll_no):
        if 1 < new_roll_no <= 100:
            self.__roll_no = new_roll_no
            print("roll number added")
        else:
            print("roll number must be between 1 to 100")
    
    def set_marks(self,new_marks):
        if new_marks < 0:
            print("marks cannot be negative")
        else:
            self.__marks = new_marks
            print("marks added")
    
s1 = Student("sameer",54,85)

s1.set_marks(-58)