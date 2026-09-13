        #  Calculator Function

def calculator(a, b, operator):
    if operator == "+":
        return a + b
    elif operator == '-':
        return a - b
    elif operator == "*":
        return a * b
    elif operator == '/':
        return a / b
    else:
        "Invalid Operators"

result = calculator(10, 25, "-")
print("result:", result)