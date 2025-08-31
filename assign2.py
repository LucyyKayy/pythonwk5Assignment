# Base class
class Animal:
    def move(self):
        print("This animal moves in some way")

# Subclasses overriding move()
class Dog(Animal):
    def move(self):
        print("🐕 Dog runs")

class Bird(Animal):
    def move(self):
        print("🐦 Bird flies")

class Fish(Animal):
    def move(self):
        print("🐟 Fish swims")

# Polymorphism in action
animals = [Dog(), Bird(), Fish()]

for animal in animals:
    animal.move()
