import random
from .HawkerClass import HawkerClass

class RaiderClass(HawkerClass):
    def __init__(self, name, health, mana):
        super().__init__(name, health, mana)
        self.mana_blood_cd = 0
    def use_double_slash(self, target):
        hit1 = random.randint(40, 50)
        hit2 = hit1 * 1.15
        self.attack(target, hit1 + hit2)
    def use_camouflage(self, target):
        chance = random.randint(1, 100)
        if chance <= 30:
            rounds = 4
        elif chance <= 70:
            rounds = 3
        else:
            rounds = 2
        self.mana -= self.mana * 0.05
        self.attack(target)
        return rounds
    def use_screw_attack(self, target):
        self.attack(target, random.randint(70, 90))
        return 1.20

    def use_posion_knife(self, target):
        damage = random.randint(40, 80) + (8 * 6)
        self.attack(target, damage)

    def use_mana_blood(self, target):
        if self.mana_blood_cd == 0:
            stolen = target.health * 0.15
            self.attack(target, stolen)
            self.mana += target.health * 0.10
            self.health += target.health * 0.05
            self.mana_blood_cd = 2