from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def make_sound(self):
        pass

class Cow(Animal):
    def make_sound(self):
        print("Maaaa")

class Dog(Animal):
    def make_sound(self):
        print("Bow Bow")

class Cat(Animal):
    def make_sound(self):
        print("meow meow")

# a = Cow()
# b = Dog()
# c = Cat()

all_animals = [Cow(), Dog(), Cat(), Dog()]

for animal in all_animals:
    animal.make_sound()



