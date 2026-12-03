from src.CharacterClass import CharacterClass
from src.SoldierClass import SoldierClass
from src.MuseClass import MuseClass
import random
from src.HawkerClass import HawkerClass
from src.DealerClass import DealerClass
from src.ClericClass import ClericClass
from src.MageClass import MageClass
from src.KnightClass import KnightClass
from src.ChampionClass import ChampionClass
from src.ScoutClass import ScoutClass
from src.RaiderClass import RaiderClass
from src.ArtisanClass import ArtisanClass
from src.BourgeoisClass import BourgeoisClass

def main():
    print('1. Muse  2. Soldier  3. Hawker  4. Dealer')
    choice1 = input('Избери герой за John (1-4): ')
    choice2 = input('Избери противник за Alex (1-4): ')

    heroes = {'1': MuseClass, '2': SoldierClass, '3': HawkerClass, '4': DealerClass}
    john = heroes.get(choice1, SoldierClass)('John', 1000, 500)
    alex = heroes.get(choice2, MuseClass)('Alex', 1000, 500)
    if round == 10:
            if type(john) is MuseClass:
                john = random.choice([ClericClass, MageClass])('John', john.health, john.mana)
            elif type(john) is SoldierClass:
                john = random.choice([KnightClass, ChampionClass])('John', john.health, john.mana)
            elif type(john) is HawkerClass:
                john = random.choice([ScoutClass, RaiderClass])('John', john.health, john.mana)
            elif type(john) is DealerClass:
                john = random.choice([ArtisanClass, BourgeoisClass])('John', john.health, john.mana)

            if type(alex) is MuseClass:
                alex = random.choice([ClericClass, MageClass])('Alex', alex.health, alex.mana)
            elif type(alex) is SoldierClass:
                alex = random.choice([KnightClass, ChampionClass])('Alex', alex.health, alex.mana)
            elif type(alex) is HawkerClass:
                alex = random.choice([ScoutClass, RaiderClass])('Alex', alex.health, alex.mana)
            elif type(alex) is DealerClass:
                alex = random.choice([ArtisanClass, BourgeoisClass])('Alex', alex.health, alex.mana)