class Laptop:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def apply_discount(self, discount_percent):
        discount_amount = self.price * (discount_percent / 100)
        self.price -= discount_amount

    def display_details(self):
        print("Brand: ", self.brand)
        print("Model: ", self.model)
        print("Price: ₹", self.price)
        
laptop = Laptop("HP", " 15", 70000)
laptop.apply_discount(40)
laptop.display_details()