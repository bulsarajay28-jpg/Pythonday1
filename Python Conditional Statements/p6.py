number = float(input("Enter a number: "))
low_bound = float(input("Enter the low bound : "))
upp_bound = float(input("Enter the upp bound : "))

if low_bound <= number <= upp_bound:
    print("The number lies within the given range.")
else:
    print("The number does not lie within the given range.")