class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def calculate_average(self):
        if not self.marks:
            return 0
        return sum(self.marks) / len(self.marks)


student = Student("Krishna", [80, 90, 70, 80])
print(f"Average marks for {student.name}: {student.calculate_average()}")