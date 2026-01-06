# Q4. The user enters a string containing a number, convert it to
#an integer, a float, a string

user = str(input("Enter the number:")) #take input for user

print(type(int(user)), int(user))  #int for converting into Integers
print(type(float(user)), float(user))  #float for converting into float 
print(type(str(user)), str(user))  #str for converting into string