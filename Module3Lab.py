# Kyle Nguyen sdev 220
# 6/29/2026


class Vehicle:
    def __init__(self, vehicleType):
        self.vehicleType = vehicleType

class Automobile(Vehicle):
    def __init__(self, vehicleType, year, make, model, doors, roof):
        super().__init__(vehicleType)  
        self.year = year
        self.make = make
        self.model = model
        self.doors = doors
        self.roof = roof

    def printModel(self):
        print(f"Vehicle type: {self.vehicleType}")
        print(f"Year: {self.year}")
        print(f"Make: {self.make}")
        print(f"Model: {self.model}")
        print(f"Number of doors: {self.doors}")
        print(f"Type of roof: {self.roof}")

newCar = Automobile(input("Enter the type of vehicle you have: "), 
    input("Enter the year your vehicle was made: "),
    input("Enter the make of your vehicle: "),
    input("Enter the model of your vehicle: "),
    input("Enter the number of doors your vehicle has: "),
    input("Enter the type of roof your vehicle has: "))

newCar.printModel()