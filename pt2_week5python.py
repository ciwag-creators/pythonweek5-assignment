# Simple program with different move() behaviors
class Car:
    def move(self):
        print("Driving")

class Plane:
    def move(self):
        print("Flying")

class Boat:
    def move(self):
        print("Sailing")

class Bird:
    def move(self):
        print("Flying")

class Fish:
    def move(self):
        print("Swimming")

# Create objects
car = Car()
plane = Plane()
boat = Boat()
bird = Bird()
fish = Fish()

# Same action, different behaviors
car.move()    
plane.move()  
boat.move()   
bird.move()   
fish.move()  
