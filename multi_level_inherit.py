class Car:
    @staticmethod
    def start():
        print("Car Started....")

    @staticmethod
    def stop():
        print("Car Stopped.")

class Mercedes(Car):
    def __init__(self, model):
        self.model = model

class GLC(Mercedes):
    def __init__(self, type):
        self.type = type

car1 = GLC("electric")
print(car1.type)
car1.start()