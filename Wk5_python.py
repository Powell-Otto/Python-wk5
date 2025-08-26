# ===============================
# Activity 1: Smartphone Example
# ===============================

class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self._storage = storage     # Encapsulation: treat as "private"

    def describe(self):
        return f"{self.brand} {self.model} with {self._storage}GB storage"

    def get_storage(self):
        return self._storage

    def add_storage(self, extra):
        self._storage += extra


class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, cooling_system):
        super().__init__(brand, model, storage)  # Inherit attributes
        self.cooling_system = cooling_system

    def describe(self):
        # Override parent method (Polymorphism)
        return f"{self.brand} {self.model} (Gaming Edition) with {self._storage}GB and {self.cooling_system} cooling"


# Test Activity 1
phone1 = Smartphone("Samsung", "Galaxy S24", 128)
phone2 = GamingPhone("Asus", "ROG Phone 8", 256, "Liquid Cooling")

print(phone1.describe())
print(phone2.describe())

phone1.add_storage(64)
print("After upgrade:", phone1.get_storage(), "GB")


# ===============================
# Activity 2: Polymorphism Example
# ===============================

class Car:
    def move(self):
        print("Driving")

class Plane:
    def move(self):
        print("Flying")

class Boat:
    def move(self):
        print("Sailing")


# Test Activity 2
vehicles = [Car(), Plane(), Boat()]
for v in vehicles:
    v.move()

