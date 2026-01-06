# Q8.Create a class Player with:
# a class variable player_count
# instant variable name and level 
# track how many players were created

class Player:
    player_count = 0  #attributes == variable

    def __init__(self,name,level): #instant variable
        self.name = name
        self.level = level

        Player.player_count += 1 #count each player


player_1 = Player("Ajay",10)
player_2 = Player("ramesh",22)
player_3 = Player("Kishor",35)

print("Total player created:",Player.player_count)