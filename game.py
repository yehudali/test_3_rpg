import random

from core.goblin import Goblin
from core.player import Player
from core.orc import Orc









class Game:

    def __init__(self):
        self.player = None
        self.monster = None
        #ניהול תקיפות
        self.attacker = None
        self.attacked = None


    # התחלת המשחק
    def start(self, player_name, monster_name):
        game_memory = Game()
        game_memory.create_player(player_name)
        game_memory.choose_random_monster(monster_name)
        game_memory.first_round()

        self.attacker.attack(self.attacker)

        #תקיפה
        while Game.battle(self.attacker):
            self.attacker, self.attacked=self.attacked, self.attacker


        Game.show_menu()






    @staticmethod
    def show_menu():
        choice=input("To 'fight' press 'f', to exit press 'e'")



    def create_player(self, name:str="yehuda1"):
        self.player=Player(name)


    def choose_random_monster(self,name:str):
        monsters=[Goblin,Orc]
        x=random.choice(monsters)
        self.monster=x(name)


    @staticmethod
    def battle(attacked):
        # בדיקה:
        if attacked.he <= 0:
            return False  # פגיעה אנושה!

        else:
            return True  # המשך!

    @staticmethod
    def roll_dice(cube_type:int):
        #
        assert cube_type == 6 or cube_type == 20
        #
        return random.randint(1,cube_type)

    def first_round(self):
        if Game.roll_dice(6) + self.player.speed >= Game.roll_dice(6) + self.monster.speed:
            self.attacker = self.player
            self.attacked = self.monster
        else:
            self.attacker = self.monster
            self.attacked = self.player


