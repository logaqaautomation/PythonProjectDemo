class Bike:
    @classmethod
    def wheels(cls):
        print("2 wheels")

    @classmethod
    def engine(cls):
        print("petrol engine")

    @classmethod
    def startmethod(cls):
        print("kick start")

class ElectricBike(Bike):
    @classmethod
    def engine(cls):
        print("electric motor")

    @classmethod
    def startmethod(cls):
        print("button start")


objBike = Bike()
objElectricBike = ElectricBike()

objBike.wheels()
objBike.engine()
objBike.startmethod()

print("-"*10)

objElectricBike.wheels()
objElectricBike.engine()
objElectricBike.startmethod()
