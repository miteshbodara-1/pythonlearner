class Animal:
    def speak(self):
        print("Animal speaks")

class Mammal:
    def has_hair(self):
        print("Mammal has hair")

class Dog(Animal, Mammal):
    def bark(self):
        print("Dog barks")

dog = Dog()
dog.speak()    # Inherited from Animal
dog.has_hair() # Inherited from Mammal
dog.bark()     # Defined in Dog
