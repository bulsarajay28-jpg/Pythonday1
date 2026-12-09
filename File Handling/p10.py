original_file = open("example.txt", "r")
backup_file = open("backup.txt", "w")

for line in original_file:
    backup_file.write(line)

original_file.close()
backup_file.close()
print("File backed up successfully.")