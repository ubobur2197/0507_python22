class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def info(self):
        return f"Brand: {self.brand}, Model: {self.model}"

class Car(Vehicle):
    def __init__(self, brand, model, year):
        super().__init__(brand, model)
        self.year = year

    def car_info(self):
        return f"{self.info()}, Year: {self.year}"

    def drive(self):
        return "Car is driving"

class Plane(Vehicle):
    def __init__(self, brand, model, wingspan):
        super().__init__(brand, model)
        self.wingspan = wingspan

    def plane_info(self):
        return f"{self.info()}, Wingspan: {self.wingspan}"

    def fly(self):
        return "Plane is flying"

class FlyingCar(Car, Plane):
    def __init__(self, brand, model, year, wingspan):
        Car.__init__(self, brand, model, year)
        Plane.__init__(self, brand, model, wingspan)

    def flying_car_info(self):
        return f"{self.car_info()}, Wingspan: {self.wingspan}"

    def transform(self):
        return "Car is transforming into a plane"

    def drive_and_fly(self):
        return f"{self.drive()}, {self.fly()}"

flying_car = FlyingCar("Toyota", "FS", 2020, 10)
print(flying_car.car_info())
print(flying_car.plane_info())
print(flying_car.flying_car_info())
print(flying_car.transform())
print(flying_car.drive_and_fly())