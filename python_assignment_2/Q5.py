# Q5. Write a funnction to return the sum of digits of a number, n.

def sum(n):
    total = 0            #store sum of digits
    while n > 0:
        digit = n % 10   #find last digit
        total += digit   
        n = n // 10      #remove last digits
    return total 

user = int(input("Enter the number:"))
Ans = sum(user)
print("sum of digits is",Ans)