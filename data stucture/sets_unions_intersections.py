x = {34, 77, 87}
y = {57, 98, 65}

print("The original set x is:", x)
print("The original set y is:", y)

# Union of two sets
z = x.union(y)
print("The union of sets x and y is:", z)

# Intersection of two sets
z = x.intersection(y)
print("The intersection of sets x and y is:", z)

# subset of two sets
print("Is x a subset of y?", x.issubset(y))
print("Is y a subset of x?", y.issubset(x))
