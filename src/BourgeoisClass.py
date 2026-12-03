import random
from .DealerClass import DealerClass

class BourgeoisClass(DealerClass):
    def __init__(self, name, health, mana):
        super().__init__(name, health, mana)
        self.max_health = health
        self.overcharge_cd = 0
        self.warrior_cd = 0
        self.damage_penalty = 1.0
    def use_gun_smash(self, target):
        damage = random.randint(50, 70) * self.damage_penalty
        self.attack(target, damage)
        if random.randint(1, 100) <= 15:
            return 1
        return 0
    def use_overcharge(self, target):
        if self.overcharge_cd == 0:
            for _ in range(3):
                self.use_gun_smash(target)
            self.damage_penalty = 0.75
            self.overcharge_cd = 6
            return 1
        return 0
    def use_employ_warrior(self, target):
        if self.warrior_cd == 0:
            warrior_health = self.max_health * 0.50
            self.attack(target, random.randint(30, 40) * self.damage_penalty)
            self.warrior_cd = 4
            return warrior_health
        return 0

    def use_aim_point(self, target):
        damage = random.randint(50, 80) * self.damage_penalty
        target.take_damage(damage)