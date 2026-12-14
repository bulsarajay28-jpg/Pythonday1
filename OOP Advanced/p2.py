#Create a class hierarchy for Vehicle → Car → ElectricCar.
class Vehicle:
    def __init__(self, make, model):
        self.make = make
        self.model = model

    def start_engine(self):
        return "Engine started."

class Car(Vehicle):
    def __init__(self, make, model, fuel_type):
        super().__init__(make, model)
        self.fuel_type = fuel_type

    def start_engine(self):
        return f"{self.make} {self.model} engine started with {self.fuel_type}."

class ElectricCar(Car):
    def __init__(self, make, model, battery_capacity):
        super().__init__(make, model, "electric")
        self.battery_capacity = battery_capacity

    def start_engine(self):
        return f"{self.make} {self.model} electric engine started with {self.battery_capacity} kWh battery."

car1 = Vehicle("Generic", "ModelX")
car2 = Car("Toyota", "Corolla", "gasoline")
car3 = ElectricCar("Tesla", "Model S", 100)

print(car1.start_engine())
print(car2.start_engine())
print(car3.start_engine())