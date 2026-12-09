file = open("example.txt", "a")
sentences = ["This is the first sentence.", "This is the second sentence.", "This is the third sentence."]
for sentence in sentences:
    file.write(sentence + "\n")
file.close()
print("Sentences successfully appended to the file.")