class Flyable:
    def __init__(self, max_altitude):
        self.max_altitude = max_altitude

    def fly(self):
        return f"Flying at maximum altitude of {self.max_altitude} meters."

class Swimmable:
    def __init__(self, max_depth):
        self.max_depth = max_depth

    def swim(self):
        return f"Swimming at maximum depth of {self.max_depth} meters."

class Duck(Flyable, Swimmable):
    def __init__(self, max_altitude, max_depth):
        Flyable.__init__(self, max_altitude)
        Swimmable.__init__(self, max_depth)

duck = Duck(200, 100)
print(duck.fly())
print(duck.swim())