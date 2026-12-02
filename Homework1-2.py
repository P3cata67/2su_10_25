import random
from .src.CharacterClass import CharacterClass

class HawkerClass(CharacterClass):
    def __init__(self, name, health, mana):
        super().__init__(name, health, mana)
    def use_stealth(self):
        if self.mana >= 20:
           self.mana -= 20
    def use_bow(self, target):
        damage = target.health * 0.35
        self.attack(target, damage)
        if random.randint(1, 3) == 1:
            return 1
        return 0