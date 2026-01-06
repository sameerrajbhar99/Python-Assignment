#Take a Ddecimal number as input (like 45.78) and output its:
#integers part - 45
#fractional part - .78

user = float(input("Enter the Decimal number:"))

integer = int(user)
fraction = user - integer

print("Integer part -",integer)
print("Fractional part -",fraction)
