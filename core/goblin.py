import random
from game import Game
from player import Player


class Goblin:
    def __init__(self, name: str):
        self.name = name
        self.he = 20
        type = "Goblin"
        self.speed = random.randint(5, 10)
        self.power = random.randint(5, 10)
        self.armor_rating = 1
        weapons = ["sakin", "cherev", "garzen"]
        self.weapon = random.choice(weapons)


    def speak(self):
        print(f"the goblin {self.name} angry!")


    # מבצע תקיפה
    def attack(self, attacked:Player): #
        if Game.roll_dice(20)+self.speed >= attacked.armor_rating:
            damage=Game.roll_dice(6)+self.power

            attacked.he-=damage



    def away_run(self):
        pass