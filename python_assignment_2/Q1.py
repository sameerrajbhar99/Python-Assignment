#Q1. Write a program that takes salary as input. Using conditional statements, calculate the final tax rate based on these rules:
#if salary < 30,000 --> 5%
#if salary is 30,000 - 70,000 --> 15%
#if salary > 70,000 --> 25%

salary = int(input("Enter your salary:")) #input for user 

#check tax rate 
if salary < 30000:
    rate = 5
elif salary <= 70000:
     rate = 15
else:
    salary > 70000
    rate = 25

tax_amount = salary * (rate/100)

print("Your tax rate:",rate)
print("Total tax amount:",tax_amount)