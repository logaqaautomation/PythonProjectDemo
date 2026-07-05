#Abstract clss: it is a blueprint for other classes
# a class should inherit ABC class and it should have at least one abstract method
from abc import ABC, abstractmethod

class vehicle(ABC):

    @abstractmethod
    def engine(self):
        pass

    @abstractmethod
    def wheels(self):
        pass

    @abstractmethod
    def headlight(self):
        pass

class motorbike(vehicle):

    def engine(self):
        print("4 stroke petrol engine")

    def wheels(self):
        print("2 wheels")

objMB = motorbike()
objMB.engine()
objMB.wheels()
objMB.headlight()