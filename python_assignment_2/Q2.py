# Q2. Write a function that take two integers a and b and print all even numbers between them(inclusive)

def function(A,B):
    for i in range(A,B):
        if i % 2 == 0:
            print(i)

#input for user            
A = int(input("Enter the first number:"))
B = int(input("Enter the second number:"))

#run function
even_number = function(A,B)
print(even_number)