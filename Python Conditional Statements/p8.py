units = float(input("Enter the number of the units consumed: "))
if units <= 200:
    bill = units * 5
elif units <= 300:
    bill = (100 * 5) + ((units - 200) * 7)
else:
    bill = (100 * 5) + (100 * 7) + ((units - 300) * 10)
    print("Your electricity bill is: ", bill)