# Simple Superhero Class with Inheritance
class Superhero:
    def __init__(self, name, secret_identity, power_level):
        self.name = name
        self.secret_identity = secret_identity
        self.power_level = power_level
    
    def use_power(self):
        print(f"{self.name} uses their power!")
    
    def reveal_identity(self):
        print(f"I am {self.secret_identity}!")

# Inherited class
class FlyingHero(Superhero):
    def __init__(self, name, secret_identity, power_level, flight_speed):
        super().__init__(name, secret_identity, power_level)
        self.flight_speed = flight_speed
    
    # Polymorphism - different implementation
    def use_power(self):
        print(f"{self.name} flies at {self.flight_speed} mph!")

# Create heroes
superman = FlyingHero("Superman", "Clark Kent", 95, 2000)
spiderman = Superhero("Spider-Man", "Peter Parker", 85)

# Demonstrate polymorphism
superman.use_power()    # Superman flies at 2000 mph!
spiderman.use_power()   # Spider-Man uses their power!

superman.reveal_identity()  # I am Clark Kent!
