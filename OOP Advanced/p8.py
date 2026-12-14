class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def introduce(self):
        print(f"My name is {self.name} and I am {self.age} years old.")

class Teacher(Person):
    def __init__(self,name,age,subject):
        super().__init__(name,age)
        self.subject=subject

    def teach(self):
        print(f"{self.name} teaches {self.subject}.")

class Student(Person):
    def __init__(self,name,age,grade):
        super().__init__(name,age)
        self.grade=grade

    def study(self):
        print(f"{self.name} is studying in grade {self.grade}.")

teacher=Teacher("Jay",35,"Mathematics")
student=Student("Daksh",15,"10th")
teacher.introduce()
teacher.teach()
student.introduce()
student.study()