# Q1. Ask the user for a string and check whether it is palindrome or no.
# A palindrome is string which is same when we read it forward & backward. 
# Eg - "madam", "racecar" etc.

user = input("Enter a String:")

if user == user[::-1]: #check forward & backward
    print(f"{user} is palindrome")  
else:
    print(f"{user} is not palindrome")

# I think here is not importants of loop