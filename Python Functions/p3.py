#Function to find factorial.
def find_factorial(n):
    if n == 0:
        return 1
    else:
        return n * find_factorial(n-1)
    
number = int(input("Enter a number: "))
factorial = find_factorial(number)
print("Factorial of", number, "is", factorial)
