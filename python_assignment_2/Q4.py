# Q4. Write a function a return the count the number of digits in a number, n.

def count_digit(n):
    count = 0
    while n > 0:
        count += 1
        n = n // 10
    return count

n = int(input("Enter the number:"))

ans = count_digit(n)
print(ans,"digit in this number")