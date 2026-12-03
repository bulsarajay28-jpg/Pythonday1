n = int(input("Enter a number: "))
reversed_n = 0
while n > 0:
    reversed_n = reversed_n * 10 + n % 10
    n //= 10
print("The reversed number is:", reversed_n)