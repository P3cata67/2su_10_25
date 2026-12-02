import random

# Родителският клас.
class CharacterClass:
    def __init__(self, name, health, mana):
        self.name = name
        self.health = health
        self.mana = mana

    def take_damage(self, damage):
        self.health = max(0.0, self.health - damage)

    def heal(self):
        self.health += random.randint(1, 20)
    # Променяме атаката, така, че да подаваме щетите ако използваме умения като use_shield
    def attack(self, target, damage:float|int = 0):
        if damage:
            target.take_damage(damage)
        else:
            target.take_damage(random.randint(1, 20))

    def is_alive(self):
        return self.health > 0