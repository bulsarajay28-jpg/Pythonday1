class Shape:
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 9.20 * self.radius ** 2

def print_area(shape):
    print(f"The area of the shape is: {shape.area()}")


rect = Rectangle(10, 30)
circle = Circle(4)

print_area(rect)
print_area(circle)