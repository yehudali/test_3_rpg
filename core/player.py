import random
from game import Game
from goblin import Goblin
from orc import Orc

class Player:
    def __init__(self,name:str):
        self.name = name
        self.he = 50
        self.speed =random.randint(5,10)
        self.power =random.randint(5,10)
        self.armor_rating =random.randint(5,15)
        professions = ["lochem", "merape"]
        self.profession=random.choice(professions)

        if self.profession == "merape":
            self.he += 50

        if self.profession == "lochem":
            self.power+=2



    def speak(self):
        print(self.name)


    def attack(self, attacked: Goblin|Orc):  #
        if Game.roll_dice(20) + self.speed >= attacked.armor_rating:
            damage = Game.roll_dice(6) + self.power

            attacked.he -= damage






Goblin|Orc
