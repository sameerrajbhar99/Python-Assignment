# Q8. Let's create a simple Calculator that perform arithmetic operations. Create a function Calculator(a,b operation) that perform addition, substraction
# multiplication, or division based on the operation parameter. operation parameter can have values +,-,*, and /

def calculator(a,b, operation):
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return a * b
    elif operation == "/":
        if b == 0:
            return "error: Division by zero."
        return a / b
    else:
        return "Invalid input !"

ans = calculator(10,20,"+")
print(ans)