
# === Activity 1: Animal Inheritance ===
class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species
    
    def make_sound(self):
        return "Some generic animal sound"

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name, "Dog")
        self.breed = breed
    
    def make_sound(self):
        return "Woof!"

# === Activity 2: Polymorphism Challenge ===
class Vehicle:
    def move(self):
        pass

class Car(Vehicle):
    def move(self):
        return "Driving 🚗"

class Plane(Vehicle):
    def move(self):
        return "Flying ✈️"

class Boat(Vehicle):
    def move(self):
        return "Sailing ⛵"
    
if __name__ == "__main__":
    # Activity 1 demo
    my_dog = Dog("Buddy", "Golden Retriever")
    print(f"{my_dog.name} says: {my_dog.make_sound()}")
    
    print()  # Empty line
    
    # Activity 2 demo
    vehicles = [Car(), Plane(), Boat()]
    for vehicle in vehicles:
        print(vehicle.move())