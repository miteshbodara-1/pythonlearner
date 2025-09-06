class Animal:
    def speak(self):
        print("Animal ")

class Dog(Animal):
    def bark(self):
        print("Dog ")

class Cat(Animal):
    def meow(self):
        print("Cat ")

dog = Dog()
dog.speak()  # Inherited from Animal
dog.bark()   # Defined in Dog

cat = Cat()
cat.speak()  # Inherited from Animal
cat.meow()   # Defined in Cat
