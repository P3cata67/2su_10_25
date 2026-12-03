import random
from .DealerClass import DealerClass

class ArtisanClass(DealerClass):
    def __init__(self, name, health, mana):
        super().__init__(name, health, mana)
        self.evasion_cd = 0
    def use_charge_shot(self, target):
        chance = random.randint(1, 100)
        if chance < 3:
            damage = 200
        elif chance <= 82:
            damage = 40
        else:
            damage = random.randint(40, 200)
        self.attack(target, damage)
    def use_tripple_shot(self, target):
        arrow1 = random.randint(60, 90)
        arrow2 = arrow1 * 0.85
        arrow3 = arrow2 * 0.85
        self.attack(target, arrow1 + arrow2 + arrow3)

    def use_evasion(self):
        if self.evasion_cd == 0:
            self.evasion_cd = 2
            if random.randint(1, 100) <= 25:
                return True
        return False
