# defining a class in python 

class Player:
    def __init__(self, name, health=100):
        if health < 0:
            raise ValueError("Health cannot be negative")
        self.name = name
        self.health = health


#__init__ is the constructor in python for intialising your data memory and allocating a space in memory
# self is alias of this keyword in cpp

# data members in python

class Player:
    def __init__(self, name, health=100):
        if health < 0:
            raise ValueError("Health cannot be negative")
        self.name = name
        self.health = health

    def take_damage(self, points):
        if points <= 0:
            raise ValueError("Damage must be positive")
        self.health = max(0, self.health - points)
        return self.health

    def heal(self, points):
        if points <= 0:
            raise ValueError("Heal amount must be positive")
        self.health += points
        return self.health

    def attack(self, target_player, points):
        # One object calling a method on another object!
        target_player.take_damage(points)

    def status(self):
        # f-strings let you embed expressions inside { }
        return f"Player(name='{self.name}', health={self.health})"

p1=Player("Suvir")
p2=Player("Bot",50)

p1.attack(p2,20)

print(p2.status())
