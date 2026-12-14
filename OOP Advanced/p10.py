class Vehicle:
    def info(self,brand):
        self.brand=brand
        print(f"Vehicle brand: {self.brand}")

class Car(Vehicle):
    def info(self,brand,model):
        super().info(brand)
        self.model=model
        print(f"Car model: {self.model}")

car=Car()
car.info("Toyota","Camry")    