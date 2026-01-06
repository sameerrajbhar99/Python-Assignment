# Q7.Write a program that takes a string from user and prints the number of spaces in the string.

string = input("Enter the string:")

count= 0 #number of space

for char in string: #check each char
    if char == " ": #find space
        count += 1


print("Number spaces in string is",count)