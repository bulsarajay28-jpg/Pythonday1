try:
    a = int(input("Enter a numerator: "))
    b = int(input("Enter a denominator: "))
    result = a / b
    print("Result = ",result)
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
