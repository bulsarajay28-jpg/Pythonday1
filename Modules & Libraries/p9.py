from datetime import date

date1 = date(2023, 6, 15)
date2 = date(2024, 6, 15)

diff = date2 - date1

print("Difference between", date2, "and", date1, "is:", diff.days, "days")