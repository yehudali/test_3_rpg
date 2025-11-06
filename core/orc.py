import random
from game import Game
from player import Player

class Orc:
    def __init__(self,name:str):
        self.name = name
        self.he = 50
        type="orc"
        self.speed =random.randint(0,5)
        self.power =random.randint(10,15)
        self.armor_rating =random.randint(2,8)
        weapons = ["sakin", "cherev", "garzen"]
        self.weapon=random.choice(weapons)


    def speak(self):
        print(f"the orc{self.name} angry!")

        # מבצע תקיפה
        def attack(self, attacked: Player):  #
            if Game.roll_dice(20) + self.speed >= attacked.armor_rating:
                damage = Game.roll_dice(6) + self.power

                attacked.he -= damage