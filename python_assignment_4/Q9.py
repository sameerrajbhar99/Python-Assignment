# Q9.Create the following classes: Herbivore, Carnivore, Omnivore with some
# attributes & methods . Then create a class Bear that inherits from all the above
# classes to showcase how multiple inhertance works.

class Herbivore:
    def eat_plants(self):
        print("eat only plants")
    
class Carnivore:
    def eat_meat(self):
        print("eat only meats")
    
class Omnivore:
    def eat_meat_and_plants(self):
        print("eat both meats & plants")
    
class Bear(Herbivore,Carnivore,Omnivore):
    def roar(self):
        print("bear roar loudly") 
    
b = Bear()

b.roar()
b.eat_plants()
b.eat_meat()
b.eat_meat_and_plants()
