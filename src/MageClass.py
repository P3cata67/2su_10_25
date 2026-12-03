import random
from MuseClass import MuseClass

class MageClass(MuseClass):
    def __init__(self, name, health, mana):
        super().__init__(name, health, mana)
        self.quick_cast_cd = 0
    def use_fireball(self, target):
        damage = random.randint(50, 80) + (5 * 3)
        self.attack(target, damage)
    def use_ice_ball(self, target):
        damage = random.randint(30, 50)
        self.attack(target, damage)
        if random.randint(1, 100) <= 15:
            return 1
        return 0
    def use_lightning_ball(self, target):
        damage = random.randint(60, 70)
        self.attack(target, damage)
        if random.randint(1, 100) <= 5:
            return 1
        return 0
    def use_quick_cast(self, target):
        if self.quick_cast_cd == 0:
            self.use_fireball(target)
            self.use_ice_ball(target)
            self.quick_cast_cd = 6