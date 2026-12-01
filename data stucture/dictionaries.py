#Create a dictionary storing student names and marks.
student_marks = {
    "Jay": 85,   
    "Daksh": 92,
    "Meet": 78,
    "Krishna": 99,
}
print("The student marks dictionary is:", student_marks)
  
#Add a new key-value pair to an existing dictionary.
student_marks["Arjun"] = 77
print("The Add student marks dictionary is:", student_marks)

#Delete a key-value pair from a dictionary.
del student_marks["Meet"]
print("The student marks dictionary after deleting Meet is:", student_marks)

#Merge two dictionaries into one.
additional_student_marks = {
    "Astha": 88,
    "Archi": 97,
}
student_marks.update(additional_student_marks)
print("The merged student marks dictionary is:", student_marks)

#Check if a key exists in a dictionary
if "Krishna" in student_marks:
    print("Krishna's marks are:", student_marks["Krishna"])
    
#Count word frequency in a given string using a dictionary.
text = "the quick brown fox jumps over the lazy dog"
word_freq = {}
for word in text.split():
    word_freq[word] = word_freq.get(word, 0) + 1
print("The word frequency dictionary is:", word_freq)

#Find the key with the maximum value in a dictionary
max_key = max(student_marks, key=student_marks.get)
print("The student with the highest marks is:", max_key, "with", student_marks[max_key], "marks")

#Reverse keys and values in a dictionary.
reversed_student_marks = {value: key for key, value in student_marks.items()}
print("The reversed student marks dictionary is:", reversed_student_marks)

#Update the value for a specific key.
student_marks["Krishna"] = 100
print("The updated student marks dictionary is:", student_marks)

#Convert a list of tuples into a dictionary.
tuple_list = [("Jay", 85), ("Daksh", 92), ("Meet", 78)]
converted_dict = dict(tuple_list)
print("The converted dictionary is:", converted_dict)