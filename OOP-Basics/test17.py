from abc import ABC, abstractmethod

#for abstract class, we can't create an object
# but it can have instance method
# it can have class and static method as well

class vehicle(ABC):

    @abstractmethod
    def engine(self):
        pass

    @abstractmethod
    def wheels(self):
        pass

    def headlight(self):
        print("LED headlight")

    @classmethod
    def seat(cls):
        print("leather seat")

    @staticmethod
    def steeringcontrol():
        print("steering wheel")

vehicle.seat()
vehicle.steeringcontrol()
