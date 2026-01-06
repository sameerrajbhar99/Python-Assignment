#Q3. Write a function that prints the digits of a number, n.
# for eg.n = 312, there are 3 digits in it 3,1 and 2 & we needs to print them. 

def print_digits(N):
    while N > 0:
        digit = N % 10         # right-most digit
        print(digit, end=", ") # same line with comma
        N = N // 10            # remove last digit

N = int(input("Enter the number:"))
print_digits(N)