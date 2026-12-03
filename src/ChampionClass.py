import random
from .SoldierClass import SoldierClass

class ChampionClass(SoldierClass):
    def __init__(self, name, health, mana):
        super().__init__(name, health, mana)
        self.max_health = health
        self.berserk_cd = 0
        self.blood_cd = 0
    def use_berserk(self):
        if self.berserk_cd == 0:
            self.health -= self.max_health * 0.10
            self.berserk_cd = 6
            chance = random.randint(1, 100)
            if chance < 5:
                return 6
            elif chance <= 40:
                return 4
            else:
                return 2
        return 0
    def use_blood_attack(self, target):
        if self.blood_cd == 0:
            stolen = target.health * 0.15
            self.attack(target, stolen)
            self.health += stolen
            self.blood_cd = 2
    def use_piercing_stab(self, target):
        damage = random.randint(50, 80) + (5 * 5)
        self.attack(target, damage)
    def use_leap_strike(self, target):
        self.attack(target, random.randint(70, 90))