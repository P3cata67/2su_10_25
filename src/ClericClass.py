import random
from .MuseClass import MuseClass

class ClericClass(MuseClass):
    def __init__(self, name, health, mana):
        super().__init__(name, health, mana)
        self.max_health = health
        self.max_mana = mana
        self.heal_cd = 0
        self.mana_cd = 0
        self.attack_up_cd = 0
        self.defense_up_cd = 0
        self.crit_cd = 0
    def use_greater_heal(self):
        if self.heal_cd == 0:
            self.health += self.max_health * 0.35
            self.heal_cd = 6
    def use_mana_restore(self):
        if self.mana_cd == 0:
            self.mana += self.max_mana * 0.65
            self.mana_cd = 4
    def use_attack_up(self, target):
        if self.attack_up_cd == 0:
            damage = random.randint(1, 20) * 1.40
            self.attack(target, damage)
            self.attack_up_cd = 5

    def use_defense_up(self):
        if self.defense_up_cd == 0:
            self.defense_up_cd = 5
            return 0.28
        return 0

    def use_critical_hit_enhance(self, target):
        if self.crit_cd == 0:
            damage = random.randint(1, 20)
            if random.randint(1, 100) <= 25:
                damage *= 2
            self.attack(target, damage)
            self.crit_cd = 5