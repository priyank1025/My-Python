class Car:
    def __init__(self, type):
        self.type = type

class Mercedes(Car):
    def __init__(self, name, type):
        super().__init__(type)
        self.name = name

car1 = Mercedes("GLC", "Petrol")
print(car1.name)
print(car1.type)