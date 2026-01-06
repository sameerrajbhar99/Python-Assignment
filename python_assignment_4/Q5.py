# Q5. Create a base class Vehicle with attributes like brand and model.
# Create two subclasses Car and Bike that add extra attributes - seats(in Car) &
# engine_cc(in Bike)

#inheritance
class Vehicle: 
    brand = "HONDA"
    model_1 = "Amaze"
    model_2 = "Shine"

class Car(Vehicle):
    def __init__(self,seats):
        self.seats = seats

class Bike(Vehicle):
    def __init__(self,engine):
        self.engine = engine

car1 = Car(4)
print(f"Brand - {car1.brand}, Model - {car1.model_1}, Seats - {car1.seats}")

bike1 = Bike("123.94cc")
print(f"Brand - {bike1.brand}, Model- {bike1.model_2}, Engine - {bike1.engine}")