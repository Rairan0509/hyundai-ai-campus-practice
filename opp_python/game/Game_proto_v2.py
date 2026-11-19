class GameObject:
    def __init__(self, name):
        self.name = name


class HP:
    def __init__(self, max_hp):
        self.max_hp = max_hp
        self.current = max_hp

    def damage(self, amount):
        self.current -= amount
        if self.current <= 0:
            self.current = 0

    def heal_full(self):
        self.current = self.max_hp

    def is_alive(self):
        return self.current > 0
            
class Item:
    def __init__(self, name):
        self.name = name

class Weapon(Item):
    def __init__(self, name, power, element):
        super().__init__(name)
        self.power = power
        self.element = Element(element)
        self.enhance = 0

    def upgrade(self):
        self.enhance += 1
        self.power += 5

    def __str__(self):
        if self.enhance == 0:
            return f"{self.name}[{self.element.name}]"
        if self.enhance >= 1:
            return f"+{self.enhance} {self.name}[{self.element.name}]"


class Element:
    def __init__(self, name):
        self.name = name

    def multiplier(self, target):
        elements ={"불": "풀", "풀": "물", "물": "불"}
        if elements[self.name] == target.name :
            return 2.0
        elif elements[target.name] == self.name :
            return 0.5
        else:
            return 1.0 


class Inventory:
    def __init__(self, capacity):pass

    def add(self):pass



class Character(GameObject):
    def __init__(self, name):
        super().__init__(name)
        self.hp = None
        self.weapon = None
        self.level = None
        self.inventory = None

    def attack(self):
        return self.weapon.power

    def equip(self):pass
    
    def upgrade_weapon(self, weapon):
        self.weapon = weapon


class Warrior(Character):
    def __init__(self, name, hp):
        super().__init__(name)
        self.hp = HP(hp)
        self.weapon = Weapon("화염검", 30, "불")


class Monster(GameObject):
    def __init__(self, hp, name, element, exp_reward, drop= None):
        super().__init__(name)
        self.hp = HP(hp)
        self.element = element
        self.exp_reward = exp_reward
        self.drop = drop

class Dragon(Monster):
    def __init__(self):
        super().__init__(300, "Dragon", "불", 500)


class Slime(Monster):
    def __init__(self):
        super().__init__(40, "Slime", "풀", 60, "물의 창")
    

class Golem(Monster):
    def __init__(self):
        super().__init__(120, "Golem", "풀", 90, "강화석")


fire = Element("불")
print(fire.multiplier(Element("풀")), fire.multiplier(Element("물")), fire.multiplier(Element("불")))
