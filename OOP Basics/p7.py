import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        area = math.pi * self.radius * self.radius
        return area
    def calculate_circumference(self):
        circumference = 2 * math.pi * self.radius
        return circumference
    def display(self):
        area = self.calculate_area()
        circumference = self.calculate_circumference()
        print("Radius: ", self.radius)
        print("Area: ", area)
        print("Circumference: ", circumference)
        
circle = Circle(7)
circle.display()