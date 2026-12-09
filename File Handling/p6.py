file = open("example.txt", "r")
specific_word = input("Enter the word to search for: ")
for line in file:
    if specific_word in line:
        print(line.strip())
file.close()