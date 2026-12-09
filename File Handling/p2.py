file = open("example.txt", "r")

lines = file.readlines()

count = len(lines)

print("Number of lines in the file:", count)

file.close()