class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def find_area(self):
        return self.length * self.width

    def find_perimeter(self):
        return 2 * (self.length + self.width)

rect = Rectangle(90, 70)
print("Area:", rect.find_area())
print("Perimeter:", rect.find_perimeter())