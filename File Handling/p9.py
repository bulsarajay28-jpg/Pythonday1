

import csv


file = open("student.csv", "r")

reader = csv.reader(file)

print("Student Details:")
print("-------------------------------")

for row in reader:
    print("{:<15} {:<10} {:<10}".format(row[0], row[1], row[2]))

file.close()