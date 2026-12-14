class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating.")

    def speak(self):
        print(f"{self.name} makes a sound.")
        
class Dog(Animal):
    def speak(self):
        print(f"{self.name} says Woof!")
class Cat(Animal):
    def speak(self):
        print(f"{self.name} says Meow!")
for pet in [Animal("pet"), Dog("Buddy"), Cat("Kitty")]:
    pet.eat()
    pet.speak()