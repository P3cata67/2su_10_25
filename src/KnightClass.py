import random
from .SoldierClass import SoldierClass

class KnightClass(SoldierClass):
    def __init__(self, name, health, mana):
        super().__init__(name, health, mana)
        self.defence_cd = 0
    def use_enhance_defence(self):
        if self.defence_cd == 0:
            self.defence_cd = 6
            return 0.70
        return 0
    def use_shield_reflect(self, target, damage):
        chance = random.randint(1, 100)
        if chance <= 5:
            self.attack(target, damage * 0.70)
        elif chance <= 50:
            self.attack(target, damage * 0.20)
        elif chance <= 80:
            self.attack(target, damage * 0.05)
    def use_impact_wave(self, target):
        self.attack(target, random.randint(80, 100))

    def use_shield_slam(self, target):
        self.attack(target, random.randint(70, 90))
        if random.randint(1, 100) <= 8:
            return 1
        return 0

    def use_one_hand_attack(self, target):
        self.attack(target, random.randint(40, 70))