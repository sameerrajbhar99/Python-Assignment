#write a program to swap values of two numbers entered by the user.

a = input("enter first number:")
b = input("enter the second number:")

print("first & Second number -->",a,",",b)

a,b = b,a  #for swaping the numbers

print("After swaping -->",a,",",b)