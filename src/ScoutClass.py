import random
from .HawkerClass import HawkerClass

class ScoutClass(HawkerClass):
    def __init__(self, name, health, mana):
        super().__init__(name, health, mana)
        self.speed_shot_cd = 0
    def use_tripple_shot(self, target):
        arrow1 = random.randint(50, 80)
        arrow2 = arrow1 * 0.85
        arrow3 = arrow2 * 0.85
        self.attack(target, arrow1 + arrow2 + arrow3)
    def use_eagle_shot(self, target):
        self.attack(target, random.randint(50, 90))
        if random.randint(1, 100) <= 35:
            return 1
        return 0
    def use_speed_shot(self, target):
        if self.speed_shot_cd == 0:
            self.use_eagle_shot(target)
            self.use_poison_arrow(target)
            self.speed_shot_cd = 6

    def use_poison_arrow(self, target):
        damage = random.randint(40, 80) + (5 * 6)
        self.attack(target, damage)