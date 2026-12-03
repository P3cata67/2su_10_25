# Създайте класовете Dealer и Hawker.
# Класът Dealer трябва да има метода use_gun().
# Ако Dealer използва use_gun() той нанася щети от 55% от оставащата кръв и кара противника да пропусне 2 рунда. Опцията за пропускане на рунд трябва да е на случаен принцип като шанса трябва да е 1 път през 5 рунда.
# Класът Hawker трябва да има методи use_stealth() и use_bow().
# Ако Hawker използва use_stealth() трябва да му използва MP като използва по 2 MP на секунда. 1 рунд е с трайност 10 секунди.
# Ако Hawker използва use_bow() той нанася щети от 35% от оставащата кръв и кара противника да пропусне 1 рунд. Опцията за пропускане на рунд трябва да е на случаен принцип като шанса трябва да е 1 път през 3 рунда.

import random

class Character:
    def __init__(self, name, health, mana):
        self.name = name
        self.health = health
        self.mana = mana

    def take_damage(self, damage):
        self.health -= damage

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

class Soldier(Character):
    # Щитът ще намали стоиността на щетите които ще поеме героят.
    def use_shield(self):
        return random.randint(1, 20) - 0.2
class Dealer(Character):
    def __init__(self, name, health, mana):
        super(). __init__(name,health, mana)
    def use_gun(self, target):
        damage = target.health * 0.55
        self.attack(target, damage)
        if random.randint(1, 5) == 1:
            return 2
        return 0
class Hawker(Character):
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

john = Soldier('John', 100, 100)
alex = Soldier('Alex', 100, 100)

round_number = 1

while john.is_alive() and alex.is_alive():
    print('Round ' + str(round_number))

    if round_number % 2 == 0:
        john.heal()
        alex.heal()

    # Атакуваме героя alex, но намаляваме щетите които ще му нанесем
    damage_reduction = john.use_shield()

    john.attack(alex, damage_reduction)

    if alex.is_alive():
        alex.attack(john)

    round_number += 1


print('Winner is')

if john.is_alive():
    print('John')
elif alex.is_alive():
    print('Alex')