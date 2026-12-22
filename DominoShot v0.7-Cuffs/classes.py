from random import randint
from random import shuffle
from random import uniform
from random import choices
from random import random
from time import sleep

class Player:
    def __init__(self, name="Player"):
        self.name = name
        self.maxHealth = 4
        self.health = self.maxHealth
        self.inventory = []
        self.inventoryMax = 2
        self.handCuffed = False
        pass
    def takeDamage(self, amount, offender):
        print(f"{self.name} took damage!")
        self.health -= amount
        print(f"{self.displayHealth()}")
        if isinstance(self, Bot) and offender != self:
            self.grudge = offender.name
        sleep(3)
    def displayHealth(self):
        health = ""
        for i in range(self.health):
            health += "❤️ "
        return health
    def getItems(self, amount=2):
        for i in range(amount):
            if self.inventoryMax == len(self.inventory):
                break
            self.inventory.append(itemLoader(roll_item()))
    def displayInventory(self):
        items = ""
        for i in self.inventory:
            items += f"{ITEM_ICONS[i.name]} "
        return items



class Bot(Player):
    def __init__(self, name="You"):
        super().__init__(name)
        self.riskBehavior = randint(0, 2)
        self.safeBehavior = 0
        self.grudge = None
        self.knownShell = "Unknown"
    def targetDecision(self, shotgun, players):

        # Use Items first
        self.itemLogic(shotgun, players)
        
        shells = shotgun.shells.copy()
        lives = len([s for s in shells if s == "Live"] )
        blanks = len([s for s in shells if s == "Blank"])

        # We know it's Live. SHOOT SOMEONE ELSE!
        if self.knownShell == "Live":
            self.knownShell = "Unknown"
            return self.targetingSystem(players)
        # If Blank, eat the chamber
        elif self.knownShell == "Blank":
            self.knownShell = "Unknown"
            return 0

        # If no lives, don't waste your turn
        if lives == 0:
            return 0
        # If either more lives, or risky. Shoot someone else
        elif lives + self.riskBehavior >= blanks + self.safeBehavior:
            return self.targetingSystem(players)
        # Else, try to hold onto turn
        elif lives + self.riskBehavior < blanks + self.safeBehavior:
            return 0
    def targetingSystem(self, players):
        targets = [p for p in players if p != self]
        onehealth = [t for t in targets if t.health == 1]
        health = targets.copy()
        health.sort(key=lambda p: p.health, reverse=False)
        # They shot me! Shoot them back!
        if self.grudge:
            self.grudge = None
            return self.findPlayer(targets, self.grudge)
        # If anyone has one health. Take them out first
        elif len(onehealth) != 0:
            if len(onehealth) == 1:
                return 1
            return randint(1, len(onehealth) - 1)
        else:
            choice = randint(0,1)
            # Pick Randomly 
            if choice == 0:
                if len(targets) == 1:
                    return 1
                return randint(0, len(targets) - 1)
            # Pick Highest Health
            if choice == 1:
                return len(health) - 1

    def findPlayer(self, players, name):
        for p in range(len(players)):
            if players[p].name == name:
                return p
        if len(players) == 1:
            return 1
        return randint(1, len(players) - 1)
    def itemLogic(self, shotgun, players):
        usingItems = True
        while usingItems:
            usingItems = False
            for i in self.inventory:
                if i.name == "Handcuffs":
                    validTargets = [p for p in players if not p == self and not p.handCuffed]
                    if len(validTargets) != 0:           
                        i.function(self, validTargets[self.targetingSystem(validTargets)])
                        self.inventory.remove(i)
                        usingItems = True
                    else:
                        print("Skipped")
                    continue
                elif i.name == "Beer":
                    # Use Beer to break up uncertainty
                    shells = shotgun.shells.copy()
                    lives = len([s for s in shells if s == "Live"] )
                    blanks = len([s for s in shells if s == "Blank"])
                    # If lives == blanks plus 50% Hesitate
                    if lives == blanks and random() < 0.50:
                        usingItems = True
                        self.inventory.remove(i)
                        i.function(self, shotgun=shotgun)
                    continue
                elif i.name == "Cigarettes":
                    if self.health != self.maxHealth:
                        usingItems = True
                        self.inventory.remove(i)
                        i.function(self, shotgun=shotgun)
                    continue
                elif i.name == "Mag Glass":
                    shells = shotgun.shells.copy()
                    lives = len([s for s in shells if s == "Live"] )
                    blanks = len([s for s in shells if s == "Blank"])
                    if self.knownShell == "Unknown" and lives != 0 and blanks != 0:
                        usingItems = True
                        i.function(self, shotgun=shotgun)
                        self.inventory.remove(i)
                    continue

            

        


class Shotgun():
    def __init__(self):
        self.shells = []
        self.damage = 1
    def useShell(self, target, shooter):
        shell = self.shells.pop(0)
        if shell == "Live":
            print("BANG!")
            target.takeDamage(self.damage, shooter)
            sleep(3)
            return False
        else:
            print("Click")
            sleep(3)
            return True
    def ejectShell(self):
        shell = self.shells.pop(0)
        print(f"A {shell} was ejected")
    def isEmpty(self):
        if len(self.shells) == 0:
            return True
        return False
    def loadShotgun(self, load):
        self.shells = self.shuffle_shells(load)
    def shuffle_shells(self, load):
        shuffled = load.copy()
        while True:
            shuffle(shuffled)
            # Check that there aren't 4 of the same shell in a row
            has_big_streak = any(
                shuffled[i] == shuffled[i+1] == shuffled[i+2] == shuffled[i+3]
                for i in range(len(shuffled) - 3)
            )
            if not has_big_streak:
                return shuffled
    def currentShell(self):
        return self.shells[0]

class Item:
    def __init__(self, name, description, function, selfUse):
        self.name = name
        self.description = description
        self.function = function
        self.selfUse = selfUse
        pass




def beer(player, target=None, shotgun=None):
    print(f"{player.name} chugged a Beer")
    if not len(shotgun.shells) == 1:
        shotgun.ejectShell()
    else:
        print("No Shell Ejected. This is the last shell")

    sleep(3)

def cig(player, target=None, shotgun=None):
    print(f"{player.name} smoked a cig. Blowing off some steam")
    if player.health < player.maxHealth:
        player.health += 1
    print(player.displayHealth())

    sleep(3)

def mag(player, target=None, shotgun=None):
    print(f" SMASH. {player.name} had broke the Magnifying Glass")
    print(f"A smile formed on their face")
    if isinstance(player, Bot):
        player.knownShell = shotgun.currentShell()
        return
    else:
        print(f"Revealed Shell: {shotgun.currentShell()}")

    sleep(3)

def handcuffs(player, target=None, shotgun=None):
    print(f"{player.name} cuffed {target.name}")
    print(f"{target.name} struggled against the binds")
    target.handCuffed = True

    sleep(3)

def itemLoader(id):
    item = items.get(id)
    name = item.get("Name")
    desc = item.get("Description")
    function = item.get("Function")
    selfUse = item.get("Self Use")

    return Item(name, desc, function, selfUse)

items = {
    "Beer": {
        "Name": "Beer",
        "Description": "Take a chug, ejects the current shell",
        "Function": beer,
        "Self Use": True
    },
    "Cigarettes": {
        "Name": "Cigarettes",
        "Description": "Smoke a cig, restores 1 charge",
        "Function": cig,
        "Self Use": True
    },
    "Mag Glass": {
        "Name": "Mag Glass",
        "Description": "Smash the glass, reveals the current shell",
        "Function": mag,
        "Self Use": True
    },
    "Handcuffs": {
        "Name": "Handcuffs",
        "Description": "Cuff another player, skips their next turn",
        "Function": handcuffs,
        "Self Use": False
    }
}

ITEM_ICONS = {
    "Beer": "🍺",
    "Cigarettes": "🚬",
    "Mag Glass": "🔍",
    "Handcuffs": "🔗", # or ⛓️
}

ITEM_POOL = [
    ("Beer", 30),    
    ("Cigarettes", 25), 
    ("Mag Glass", 20) ,
    ("Handcuffs", 15)
]

def roll_item():
    items, weights = zip(*ITEM_POOL)
    return choices(items, weights=weights, k=1)[0]