class Shop:
    def __init__(self, shop_name):
        self.shop_name = shop_name
        self.products = []

    def add_product(self, product):
        self.products.append(product)
        print(product, "added successfully!")

    def list_products(self):
        print("\n----- Product List -----")
        print("Shop Name:", self.shop_name)

        if len(self.products) == 0:
            print("No products available.")
        else:
            for product in self.products:
                print("-", product)



shop = Shop("ABC Store")


shop.add_product("Laptop")
shop.add_product("Mobile")
shop.add_product("Headphones")
shop.add_product("Keyboard")


shop.list_products()
