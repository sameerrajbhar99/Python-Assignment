# Write a function is_prime(n) that returns True if n is prime number and False otherwise, using loop

def is_prime(n):
    if n <= 1: # 1 and numbers below are not prime
        return False
    
    for i in range(2,n):
        if n % i == 0:
            return False

    return True   #if loop ends, number is True

ans = is_prime(1)
print(ans)