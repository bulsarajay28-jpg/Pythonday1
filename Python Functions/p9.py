def find_area(length, width):
    return length * width

rect_length = float(input("Enter the length of the rectangle: "))
rect_width = float(input("Enter the width of the rectangle: "))
area = find_area(rect_length, rect_width)
print("Area of the rectangle:", area)