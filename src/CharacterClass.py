import random

# Родителският клас.
class CharacterClass:
    def __init__(self, name, health, mana, stamina = 0):
        self.name = name
        self.health = health
        self.max_health = health
        self.mana = mana
        self.max_mana = mana
        self.stamina = stamina
        self.max_stamina = stamina
        self.min_attack = 1
        self.max_attack = 20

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
    def restore_stats(self, mana_add, stamina_add, health_add):
        self.mana = min(self.max_mana, self.mana + mana_add)
        self.stamina = min(self.max_stamina, self.stamina + stamina_add)
        self.health = min(self.max_health, self.health + health_add)