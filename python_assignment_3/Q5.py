# Q5.Create a dictionary where:
# Keys = student name
# Values = marks (integer)
# write a menu-based program where user presses a key ('A','B','C','D')
# depending on the operation they want to perform on the dictionary:
# 1. A - add a Student
# 2. B - Update marks
# 3. C - Search all student and marks
# 4. D - Display all student and marks

print('''***Operation Menu***
    1. A - add a Student
    2. B - Update marks
    3. C - Search all student and marks
    4. D - Display all student and marks \n''')


user = input("Enter the operation:")

Student = {"aman":98,"sachin":85,"kapil":64,"vivek":74,"rahul":79}

if user.lower() == "a": #if operation is 'A'
    add_student = input("Enter the Student name:")
    add_marks = int(input("Enter the Student marks:"))

    adding = {add_student : add_marks} #dictionary format

    Student.update(adding)  #updating dictionary
    print(Student)


elif user.lower() == "b": #if operation is 'B'
    find_student = input("Enter the Student name:") #finding name
    add_marks = int(input("Enter the Student marks:")) #adding marks

    adding = {find_student : add_marks} #assign marks

    Student.update(adding)
    print("marks updated!")
    print(Student)

elif user.lower() == "c": #if operation is "c"
    find_student = input("Enter the Student name:") #finding name

    print(Student.get(find_student)) #print value
    

elif user.lower() == "d": #if operation is "d"
    print(Student) #print all student name


else:
    print("Invalid input!")  # if user put none of operation 