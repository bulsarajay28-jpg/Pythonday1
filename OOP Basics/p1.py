
class Car:
    def __init__(self, brand, model, speed=0):
        self.brand = brand
        self.model = model
        self.speed = speed

    def accelerate(self, amount):
        self.speed += amount
        print(f"Accelerating... Current speed: {self.speed} km/h")

    def brake(self, amount):
        self.speed -= amount

        if self.speed < 0:
            self.speed = 0

        print(f"Braking... Current speed: {self.speed} km/h")

    def display_info(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Speed: {self.speed} km/h")



my_car = Car("Toyota", "Fortuner")

my_car.display_info()

my_car.accelerate(50)

my_car.accelerate(20)

my_car.brake(30)

my_car.display_info()
