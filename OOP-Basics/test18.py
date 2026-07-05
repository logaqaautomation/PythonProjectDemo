from abc import ABC, abstractmethod

#for abstract class, we can't create an object
# To access the instance method present in the abstract class, we should create a child class with all
# implementation and then the child class object can be used for accessing it

class vehicle(ABC):

    @abstractmethod
    def engine(self):
        pass

    def headlight(self):
        print("LED headlight")

    @classmethod
    def seat(cls):
        print("leather seat")

    @staticmethod
    def steeringcontrol():
        print("steering wheel")

class Car(vehicle):
    def engine(self):
        print("4 cylinder petrol 1500 cc engine")
class Bike(vehicle):
    pass

objCar = Car()
objCar.engine()
objCar.headlight()

# Car is a vehicle
# Bike is a vehicle
# has a type relationship
