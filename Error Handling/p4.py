try:
    a = int(input("Enter a number: "))
    print("You entered:", a)
except ValueError:
    print("Error: Please enter a valid integer.")
except Exception as e:
    print("An unexpected error occurred : ", a)