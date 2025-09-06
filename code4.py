class Animal:
    def speak(self):
        print("Animal ")

class Dog(Animal):
    def bark(self):
        print("Dog barks")

dog = Dog()
dog.speak()  # Inherited from Animal
dog.bark()   # Defined in Dog
