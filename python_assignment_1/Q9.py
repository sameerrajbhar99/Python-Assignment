# Ask the user for: Principle(p), Rate(R), Time(T). Convert all to float and compute simple interest:
# Formula: SI = (P * R * T)/100

#input for user
principle = float(input("Enter the Principle:"))
Rate = float(input("Enter the Rate:"))
Time = float(input("Enter the Time:"))

SI = (principle * Rate * Time) / 100  #according to formula

print("Simmple Interest is",SI)

