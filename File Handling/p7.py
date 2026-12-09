file = open("example.txt", "r")

content = file.read()

file.close()

old_word = input("Enter the word to replace: ")
new_word = input("Enter the new word: ")

content = content.replace(old_word, new_word)

file = open("example.txt", "w")

file.write(content)

file.close()

print("Word replaced successfully!")
