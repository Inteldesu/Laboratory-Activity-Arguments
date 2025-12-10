def compute(operation, num1, num2=1):
    if operation == "add":
        return num1 + num2
    elif operation == "multiply":
        return num1 * num2
    elif operation == "subtract":
        return num1 - num2
    else:
        return "Invalid Operation"

print(compute("add", 5, 10))
print(compute("multiply", num1=3, num2=4))
print(compute("subtract", 20))
print(compute("to the power of", 9))