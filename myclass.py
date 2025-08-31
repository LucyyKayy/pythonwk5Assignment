# Base class
class Superhero:
    def __init__(self, name, power, city):
        self.name = name
        self.power = power
        self.city = city

    def introduce(self):
        print(f"I am {self.name} from {self.city} and my superpower is {self.power}!")

# Subclass (inherits from Superhero)
class FlyingHero(Superhero):
    def __init__(self, name, power, city, flight_speed):
        super().__init__(name, power, city)  # Initialize base class
        self.flight_speed = flight_speed

    # Overriding method to show extra info
    def introduce(self):
        print(f"I am {self.name}, I fly at {self.flight_speed} km/h! My power: {self.power}.")

# Create objects
hero1 = Superhero("Strongman", "Super Strength", "Metro City")
hero2 = FlyingHero("Skyhawk", "Flight", "Cloud City", 500)

hero1.introduce()  # I am Strongman from Metro City and my superpower is Super Strength!
hero2.introduce()  # I am Skyhawk, I fly at 500 km/h! My power: Flight.
