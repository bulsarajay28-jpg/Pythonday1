#Grade calculator based on marks: 90+ = A, 80+ = B, else C.
marks = int(input("Enter your marks: "))
if marks >= 90:
    print("You got grade A.")
elif marks >= 80:
    print("You got grade B.")
else:
    print("You got grade C.")