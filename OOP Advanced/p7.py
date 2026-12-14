#Create a class with private attributes and getter/setter methods.
class Student:
    def __init__(self, name, age,marks):
        self.__name = name
        self.__age = age
        self.__marks = marks
    def get_name(self):
        return self.__name
    def get_age(self):
        return self.__age
    def get_marks(self):
        return self.__marks
    def set_name(self, name):
        self.__name = name
    def set_age(self, age):
        if age > 0:
            self.__age = age
        else:
            print("Invalid age. Please enter a positive value.")
    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks. Please enter a value between 0 and 100.")
    def display_info(self):
        print(f"Name: {self.__name}, Age: {self.__age}, Marks: {self.__marks}")
s1 = Student("Diks", 20, 85)

print("Original Information:")
s1.display_info()

s1.set_name("Diksh")
s1.set_age(21)  
s1.set_marks(90)

print("\nUpdated Information:")
print(f"Name: {s1.get_name()}, Age: {s1.get_age()}, Marks: {s1.get_marks()}")
