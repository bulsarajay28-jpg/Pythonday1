file1 = open("file1.txt", "r")
file2 = open("file2.txt", "r")
merged_file = open("merged.txt", "w")

for line in file1:
    merged_file.write(line)

for line in file2:
    merged_file.write(line)

file1.close()
file2.close()
merged_file.close()
print("Contents of file1 and file2 have been merged into merged.txt.")