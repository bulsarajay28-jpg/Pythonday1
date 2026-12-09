file = open("example.txt", "w")
for i in range(5):
    sentence = input("Enter a sentence: ")
    file.write(sentence + "\n")
file.close()
print("5 sentences successfully written to the file.")