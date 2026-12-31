from random import randint
from random import shuffle
from random import uniform
from random import choices
from random import random
from time import sleep
from ui import Colors
from ui import format_row
from helper_functions import inputValidation
import pygame
import os
import math



# Hide Pygame's "Hello from the pygame community" print statement
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"

pygame.mixer.init()

# Preload sound effects
SFX = {
    "live": pygame.mixer.Sound("sounds/live.mp3"),
    "blank": pygame.mixer.Sound("sounds/click.mp3"),
    "slug": pygame.mixer.Sound("sounds/slug.mp3"),
    "heal": pygame.mixer.Sound("sounds/heal.mp3"),
    "victory": pygame.mixer.Sound("sounds/victory.mp3"),
    "load": pygame.mixer.Sound("sounds/load.mp3"),
    "rack": pygame.mixer.Sound("sounds/rack.mp3"),
    "blood": pygame.mixer.Sound("sounds/blood.mp3"),
    "beer": pygame.mixer.Sound("sounds/beer.mp3"),
    "cig": pygame.mixer.Sound("sounds/cig.mp3"),
    "inverter": pygame.mixer.Sound("sounds/inverter.mp3"),
    "handcuffs": pygame.mixer.Sound("sounds/handcuffs.mp3"),
    "mag": pygame.mixer.Sound("sounds/mag.mp3"),
    "mirror": pygame.mixer.Sound("sounds/mirror.mp3"),
    "pills": pygame.mixer.Sound("sounds/pills.mp3"),
    "pizza": pygame.mixer.Sound("sounds/pizza.mp3"),
    "saw": pygame.mixer.Sound("sounds/saw.mp3"),
    "music": pygame.mixer.Sound("sounds/music.wav"),
    "dead": pygame.mixer.Sound("sounds/dead.mp3"),
    "regen": pygame.mixer.Sound("sounds/regen.mp3"),
    "aim": pygame.mixer.Sound("sounds/aim.mp3"),
    "achievement": pygame.mixer.Sound("sounds/achievement.mp3"),
    "charge": pygame.mixer.Sound("sounds/charge.mp3"),
    "shock": pygame.mixer.Sound("sounds/shock.mp3")
}


class Player:
    def __init__(self, name="Player", health = 3):
        self.name = name
        self.maxHealth = health
        self.health = self.maxHealth
        self.inventory = []
        self.inventoryMax = 4
        self.handCuffed = False
        self.timesEaten = 0
        self.forcedSelf = False
        self.timesShot = 0
        self.timesShooting = 0
        self.timesNearDeath = 0
        self.timesSmoked = 0
        self.timesDrunk = 0
        self.kills = 0
        self.selfDamage = 0
        self.inverts = 0
        self.saws = 0
        self.cuffs = 0
        self.reflects = 0
        self.damageDealt = 0
        self.pops = 0
        self.checks = 0
        self.killedBy = ""
        self.position = ""
        pass
    def takeDamage(self, amount, offender):
        SFX["blood"].play()
        print(f"{self.name} took damage!")
        if self == offender:
            self.selfDamage += 1
            if isinstance(self, Account):
                self.updateAchievements("self_hits")
        else:
            offender.damageDealt += amount
        self.health -= amount
        if self.health >= 1:
            SFX["charge"].play()
            sleep(1)
            SFX["shock"].play()
        if self.health < 1:
            if offender != self:
                if isinstance(offender, Account):
                    offender.updateAchievements("kills")
                offender.kills += 1
                self.killedBy = offender.name
            else:
                self.killedBy = "Gun Misuse"
            sleep(0.5)
            SFX["dead"].play()
        if self.health == 1:
            self.timesNearDeath += 1
        print(f"{self.displayHealth()}")
        if isinstance(self, Bot) and offender != self:
            self.grudge = offender
        sleep(1)
    def displayHealth(self):
        health = ""
        for i in range(self.health):
            health += "❤️ "
        return health
    def getItems(self, amount=4):
        for i in range(amount):
            if self.inventoryMax == len(self.inventory):
                break
            self.inventory.append(itemLoader(draw_item()))
    def displayInventory(self):
        items = ""
        for i in self.inventory:
            items += f"{ITEM_ICONS[i.name]} "
        return items

class Account(Player):
    def __init__(self, name="Player", health=3, level=1, xp= 0):
        super().__init__(name, health)
        self.name = name
        self.level = level
        self.xp = xp
        self.toNextLevel = self.level * 100
        self.achievements = []
    def addXP(self, amount):
         self.xp += amount
         if self.xp >= self.toNextLevel:
             self.levelUP()
         print(f"{self.name} - Lv.{self.level}")
         print(f"XP: {self.progressBar(self.xp, self.toNextLevel)} {self.xp}/{self.toNextLevel}")
    def levelUP(self):
        self.level += 1
        print(f"LEVEL UP!\nYou're now Level {self.level}")
        self.xp =  self.xp - self.toNextLevel
        self.toNextLevel = 100 * self.level
    def accountSettings(self):
        print(f"Lv.{self.level} {self.progressBar(self.xp, self.toNextLevel)} {self.xp}/{self.toNextLevel}")
        print(format_row("[0] Change Name"))
        print(format_row("[1] Achievements"))
        print(format_row("[2] Back"))
        selection = inputValidation(range(3))
        if selection == 0:
            self.name = input("Enter your new name: ")
        if selection == 1:
            print(f"{Colors.YELLOW}{Colors.BOLD}\tAchievements{Colors.RESET}")
            completed = len([a for a in self.achievements if a.complete])
            print(f"{self.progressBar(completed, len(self.achievements))}({completed}/{len(self.achievements)})")
            for achieve in self.achievements:
                achieve.displayAchievement()
            input("Press Enter to Leave")
        if selection == 2:
            return
    def progressBar(self, progress, needed):
        xp = math.floor((progress / needed) * 10)
        bar = "["
        for i in range(10):
            if xp > i:
                bar += f"{Colors.GREEN}#{Colors.RESET}"
            else:
                bar += f"{Colors.GRAY}-{Colors.RESET}"
        bar += "]"
        return bar
    ''' Long ass boi, meant to make sure your damn stats can change.
        ... why did I make accounts again?
    '''
    def resetGameStats(self):
        self.handCuffed = False
        self.timesEaten = 0
        self.forcedSelf = False
        self.timesShot = 0
        self.timesShooting = 0
        self.timesNearDeath = 0
        self.timesSmoked = 0
        self.timesDrunk = 0
        self.kills = 0
        self.selfDamage = 0
        self.inverts = 0
        self.saws = 0
        self.cuffs = 0
        self.reflects = 0
        self.damageDealt = 0
        self.pops = 0
        self.checks = 0
        self.killedBy = ""
        self.position = ""
        self.inventory.clear()
    def initializeAchievements(self):
        for key in ACHIEVEMENT_DATA.keys():
            self.achievements.append(createAchievement(key))
    def updateAchievements(self, stat):
        for ach in self.achievements:
            if ach.stat == stat and not ach.complete:
                ach.updateAchievement()
class Achievement():
    def __init__(self, title, desc, req, stat):
        self.title = title
        self.desc = desc
        self.req = req
        self.stat = stat
        self.progress = 0
        self.complete = False
    def updateAchievement(self):
        self.progress += 1
        if self.progress >= self.req:
            self.complete = True
            print(f"{Colors.YELLOW}{Colors.BOLD}ACHIEVEMENT UNLOCKED{Colors.RESET}\n{self.title}")
            SFX["achievement"].play()
    def displayAchievement(self):
        print(f"{Colors.GREEN}[✓]{Colors.RESET} {self.title} - {self.desc}" if self.complete else f"{Colors.RED}[X]{Colors.RESET} {self.title} - {self.desc}" )
        print(self.progressBar())
    def progressBar(self):
        percent = math.floor((self.progress / self.req) * 100)
        progress = math.floor((self.progress / self.req) * 10)
        bar = "["
        for i in range(10):
            if progress > i:
                bar += f"{Colors.GREEN}#{Colors.RESET}"
            else:
                bar += f"{Colors.GRAY}-{Colors.RESET}"
        bar += f"]({percent}%)"
        return bar

def createAchievement(key):
    title = ACHIEVEMENT_DATA[key].get("title")
    desc = ACHIEVEMENT_DATA[key].get("desc")
    req = ACHIEVEMENT_DATA[key].get("req")
    stat = ACHIEVEMENT_DATA[key].get("stat")
    return Achievement(title, desc, req, stat)


ACHIEVEMENT_DATA = {
    "take_aim": {
        "title": "Take Aim",
        "desc": "Use the Shotgun for the first time",
        "stat": "shots_fired",
        "req": 1,
    },
    "first_kill": {
        "title": "What have I done?",
        "desc": "Get your first kill",
        "stat": "kills",
        "req": 1,
    },
    "self_hit": {
        "title": "Ow, that hurt.",
        "desc": "Aim a live shell at your own face",
        "stat": "self_hits",
        "req": 1,
    },
    "participant": {
        "title": "Participant",
        "desc": "Complete one match",
        "stat": "matches_played",
        "req": 1,
    },
    "first_win": {
        "title": "Bazillionaire",
        "desc": "Win your first match",
        "stat": "wins",
        "req": 1,
    },
    "spectator": {
        "title": "Spectator",
        "desc": "Watch and finish your first Bot Match",
        "stat": "bot_matches_watched",
        "req": 1,
    },
    "kills_10": {
        "title": "Getting used to it",
        "desc": "Get 10 kills",
        "stat": "kills",
        "req": 10,
    },
    "kills_50": {
        "title": "Maybe we should stop",
        "desc": "Get 50 kills",
        "stat": "kills",
        "req": 50,
    },
    "kills_100": {
        "title": "Probably on a watch list",
        "desc": "Get 100 kills, now go out to touch grass",
        "stat": "kills",
        "req": 100,
    },
    "games_10": {
        "title": "Regular",
        "desc": "Complete 10 games",
        "stat": "matches_played",
        "req": 10,
    },
    "games_25": {
        "title": "Addicted to Gambling",
        "desc": "Complete 25 games",
        "stat": "matches_played",
        "req": 25,
    },
    "bots_10": {
        "title": "I love Bots!",
        "desc": "Watch 10 bot games",
        "stat": "bot_matches_watched",
        "req": 10,
    },
}



class Bot(Player):
    def __init__(self, name="You", health=3):
        super().__init__(name, health)
        self.riskBehavior = randint(0, 1)
        self.safeBehavior = 0
        self.grudge = None
        self.knownShell = "Unknown"
    def targetDecision(self, shotgun, players):

        
        shells = self.calculateShells(shotgun)
        lives = shells.get("danger")
        blanks = shells.get("safe")

        # Not much you can do about that one Champ
        if self.forcedSelf:
            return self

        # We know it's Live. SHOOT SOMEONE ELSE!
        if SHELL_STATUS.get(self.knownShell) == "Danger":
            self.knownShell = "Unknown"
            return self.targetingSystem(players, shotgun)
        # If Blank, eat the chamber
        elif SHELL_STATUS.get(self.knownShell) == "Safe":
            self.knownShell = "Unknown"
            return self

        # If no lives, don't waste your turn
        if lives == 0:
            return self 
        if blanks == 0:
            return self.targetingSystem(players, shotgun)

        # At 1 HP, never gamble on self if any danger shell remains
        if self.health == 1:
            return self.targetingSystem(players, shotgun)
        # If either more lives, or risky. Shoot someone else
        elif lives + self.riskBehavior >= blanks:
            return self.targetingSystem([p for p in players if p != self], shotgun)
        # Else, try to hold onto turn
        elif lives + self.riskBehavior < blanks:
            return self
    def targetingSystem(self, targets, shotgun):
        # if we have a Grudge, attack them
        if self.grudge == None or self.grudge.health < 1:
            self.grudge = None
        if self.grudge != None:
            return self.grudge
        if shotgun.damage == 2:
        # Sort from most to least health
            targets.sort(key = lambda p: p.health, reverse = True )
        return targets[randint(0, len(targets) - 1)]

    def preChoiceItems(self, shotgun):
        for i in self.inventory:
            if i.name == "Schrodinger's Shell":
                self.inventory.remove(i)
                i.function(self, shotgun=shotgun)
        for i in self.inventory:
            if i.name == "Cigarettes":
                if self.health != self.maxHealth:
                    self.inventory.remove(i)
                    i.function(self, shotgun=shotgun)
                continue
        for i in self.inventory:
            if i.name == "Mag Glass":
                shells = self.calculateShells(shotgun)
                lives = shells.get("danger")
                blanks = shells.get("safe")
                if SHELL_STATUS.get(self.knownShell) == "Unknown" and lives != 0 and blanks != 0:
                    i.function(self, shotgun=shotgun)
                    self.inventory.remove(i)
                continue
        for i in self.inventory:
            if i.name == "Inverter":
                shells = self.calculateShells(shotgun)
                if SHELL_STATUS.get(self.knownShell) == "Safe" and self.forcedSelf:
                    continue
                # If we are forced to aim at ourself, and we know it's Dangerous, flip to safe to save ourselves
                if self.forcedSelf and SHELL_STATUS.get(self.knownShell) == "Danger":
                    i.function(self, shotgun=shotgun)
                # Don't shoot yourself with a live, dummy
                elif not self.forcedSelf and (SHELL_STATUS.get(self.knownShell) == "Safe" or shells.get("danger") == 0):
                    i.function(self, shotgun=shotgun)
                    self.inventory.remove(i)
                continue
        for i in self.inventory:
            if i.name == "Beer":
                # Don't use a Beer if we know the current shell
                if SHELL_STATUS.get(self.knownShell) != "Unknown":
                    continue
                # Use Beer to break up uncertainty
                shells = self.calculateShells(shotgun)
                lives = shells.get("danger")
                blanks = shells.get("safe")
                # If lives == blanks or if there's a small mix of lives and blanks left
                if lives == blanks or (lives + blanks <=3 and lives != 0 and blanks != 0):
                    self.inventory.remove(i)
                    i.function(self, shotgun=shotgun)
                continue
        for i in self.inventory:
            if i.name == "Pizza Slice":
                if self.health != self.maxHealth and self.health > 2:
                    self.inventory.remove(i)
                    i.function(self, shotgun=shotgun)
                continue
        for i in self.inventory:
            if i.name == "Expired Medicine":
                # Use as a Gamble
                if self.health != self.maxHealth and self.health > 1:
                    self.inventory.remove(i)
                    i.function(self, shotgun=shotgun)
                continue
    def postChoiceItems(self, shotgun, target):
        for i in self.inventory:
            if i.name == "Saw":
                if shotgun.damage == 2:
                    continue
                shells = self.calculateShells(shotgun)
                if shells.get("safe") == 0 or SHELL_STATUS.get(self.knownShell) == "Danger":
                    i.function(self, shotgun=shotgun)
                    self.inventory.remove(i)
        for i in self.inventory:
            if i.name == "Vanity Mirror":
                if target.handCuffed:
                    continue
                else:
                    # DON'T WASTE UNLESS YOU KNOW YOU'RE HITTING SOMEONE. YOU USELESS DOLLAR TREE BRAND BOT
                    i.function(self, target=target)
                    self.inventory.remove(i)
        for i in self.inventory:
            if i.name == "Handcuffs":
                if target.handCuffed:
                    continue
                else:
                    # DON'T WASTE UNLESS YOU KNOW YOU'RE HITTING SOMEONE. YOU USELESS DOLLAR TREE BRAND BOT
                    shells = self.calculateShells(shotgun)
                    if shells.get("safe") == 0 or SHELL_STATUS.get(self.knownShell) == "Danger":
                        i.function(self, target=target)
                        self.inventory.remove(i)
    def calculateShells(self, shotgun):
        shells = shotgun.shells.copy()
        danger = len([s for s in shells if s in ("Live", "Slug")])
        safe = len([s for s in shells if s in ("Blank", "Healing")])
        return {"safe": safe, "danger": danger}



            

        


class Shotgun():
    def __init__(self):
        self.shells = []
        self.damage = 1
    def useShell(self, target, shooter):
        shell = self.shells.pop(0)
        shooter.timesShooting += 1
        if isinstance(shooter, Account):
            shooter.updateAchievements("shots_fired")
        shooter.forcedSelf = False
        if shell == "Unknown":
            choice = randint(0, 3)
            if choice == 0:
                shell = "Live"
            if choice == 1:
                shell = "Blank"
            if choice == 2:
                shell = "Slug"
            if choice == 3:
                shell = "Healing"
        if shell == "Live":
            print(f"{Colors.RED}BANG!{Colors.RESET}")
            SFX["live"].play()
            target.takeDamage(self.damage, shooter)
            target.timesShot += 1
            SFX["rack"].play()
            self.damage = 1
            sleep(2)
            return False
        if shell == "Slug":
            print(f"{Colors.YELLOW}POW!{Colors.RESET}")
            SFX["slug"].play()
            target.takeDamage(self.damage + 1, shooter)
            target.timesShot += 1
            SFX["rack"].play()
            self.damage = 1
            sleep(2)
            return False
        if shell == "Healing":
            print(f"{Colors.GREEN}Sparkle!{Colors.RESET}")
            SFX["heal"].play()
            SFX["regen"].play()
            print(f"{target.name} felt better")
            target.health += 1
            if target.health > target.maxHealth:
                target.health = target.maxHealth
            print(f"{target.displayHealth()}")
            sleep(1)
            SFX["rack"].play()
            sleep(2)
            self.damage = 1
            return True
        else:
            print(f"{Colors.BLUE}Click{Colors.RESET}")
            SFX["blank"].play()
            sleep(1)
            SFX["rack"].play()
            self.damage = 1
            sleep(2)
            return True
    def ejectShell(self):
        shell = self.shells.pop(0)
        print(f"A {shell} was ejected")
    def isEmpty(self):
        if len(self.shells) == 0:
            return True
        return False
    def loadShotgun(self, load):
        self.shells = load
    def shuffleShells(self):
        shuffled = self.shells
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
    def showLoad(self):
        shells = ""
        for shell in self.shells:
            shells += SHELL_ICONS[shell]
        return shells

class Item:
    def __init__(self, name, description, function, selfUse):
        self.name = name
        self.description = description
        self.function = function
        self.selfUse = selfUse
        pass




def beer(player, target=None, shotgun=None):
    SFX["beer"].play()
    print(f"{player.name} chugged a Beer")
    player.timesDrunk += 1
    if not len(shotgun.shells) == 1:
        shotgun.ejectShell()
        sleep(1)
        SFX["rack"].play()
    else:
        print("No Shell Ejected. This is the last shell")

    sleep(2)

def cig(player, target=None, shotgun=None):
    SFX["cig"].play()
    print(f"{player.name} smoked a cig. Blowing off some steam")
    player.timesSmoked += 1
    if player.health < player.maxHealth:
        player.health += 1
    print(player.displayHealth())
    sleep(0.5)
    SFX["regen"].play()

    sleep(2.5)

def mag(player, target=None, shotgun=None):
    SFX["mag"].play()
    player.checks += 1
    print(f" SMASH. {player.name} had broke the Magnifying Glass")
    print(f"A smile formed on their face")
    if isinstance(player, Bot):
        player.knownShell = shotgun.currentShell()
        sleep(3)
        return
    else:
        print(f"Revealed Shell: {SHELL_ICONS[shotgun.currentShell()]}")

    sleep(3)

def handcuffs(player, target=None, shotgun=None):
    player.cuffs += 1
    SFX["handcuffs"].play()
    print(f"{player.name} cuffed {target.name}")
    print(f"{target.name} struggled against the binds")
    # Cuff and shoot them
    player.grudge = target
    target.handCuffed = True

    sleep(3)

def saw(player, target=None, shotgun=None):
    player.saws += 1
    SFX["saw"].play()
    print(f"{player.name} sawed the barrel of the Shotgun")
    shotgun.damage = 2
    sleep(3)

inverterRules = {
    "Live": "Blank",
    "Blank": "Live",
    "Slug": "Healing",
    "Healing": "Slug",
    "Unknown": "Unknown"
}

def inverter(player, target=None, shotgun=None):
    player.inverts += 1
    SFX["inverter"].play()
    print(f"{player.name} inverted the current Shell's Polarity")

    new = inverterRules.get(shotgun.shells[0])
    
    shotgun.shells[0] = new
    if isinstance(player, Bot):
        player.knownShell = new
    
    sleep(3)

def med(player, target=None, shotgun=None):
    SFX["pills"].play()
    chance = randint(0, 1)
    player.pops += 1
    print(f"{player.name} popped some expired pills")
    sleep(3)
    if chance == 0:
        player.takeDamage(1, player)
    elif chance == 1:
        print(f"{player.name} felt better")
        SFX["regen"].play()
        player.health += 2
        if player.health > player.maxHealth:
            player.health = player.maxHealth
        print(f"{player.displayHealth()}")
        sleep(3)

    return

def pizza(player, target=None, shotgun=None):
    SFX["pizza"].play()
    print(f"{player.name} ate a Pizza Slice")
    player.timesEaten += 1
    sleep(3)
    if player.timesEaten % 3 ==  0:
        print(f"Mamma Mia! {player.name}'s Stomach gave out from excess Sodium and Grease!")
        player.takeDamage(2, player)
    else:
        print(f"{player.name} felt better")
        SFX["regen"].play()
        player.health += 1
        if player.health > player.maxHealth:
            player.health = player.maxHealth
        print(f"{player.displayHealth()}")
        sleep(3)

    return

def mirror(player, target=None, shotgun=None):
    SFX["mirror"].play()
    player.reflects += 1
    print(f"{player.name} pointed the Mirror at {target.name}")
    print(f"{target.name} could only think of themselves")
    # Cuff and shoot them
    player.grudge = target
    target.forcedSelf = True

    sleep(3)

def unknownShell(player, target=None, shotgun=None):
    SFX["rack"].play()
    print(f"{player.name} inserted Schrodinger's Shell into the Gun")
    if len(shotgun.shells) == 1:
        shotgun.append("Unknown")
    shotgun.shells.insert(randint(1, len(shotgun.shells) - 1), "Unknown")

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
    },
        "Saw": {
        "Name": "Saw",
        "Description": "Saw off the barrel, doubles the next shot's damage",
        "Function": saw,
        "Self Use": True
    },
    "Inverter": {
        "Name": "Inverter",
        "Description": "Flip the polarity, swaps the current shell between Live and Blank",
        "Function": inverter,
        "Self Use": True
    },
    "Med": {
        "Name": "Med",
        "Description": "Take a sketchy dose, 50% chance to restore 2 charges or lose 1",
        "Function": med,
        "Self Use": True
    },
    "Pizza": {
        "Name": "Pizza Slice",
        "Description": "Enjoy a Warm Pizza Slice, but every 3rd slice loses 2 charges",
        "Function": pizza,
        "Self Use": True
    }, 
    "Adrenaline":{
        "Name": "Adrenaline",
        "Description": "Spike up, steal an opponent's item",
        "Function": pizza,
        "Self Use": False
    },
    "Mirror": {
        "Name": "Vanity Mirror",
        "Description": "Make an opponent look at themselves, forcing them to aim at themselves next turn",
        "Function": mirror,
        "Self Use": False
    },
    "Schrodinger's Shell":{
        "Name": "Schrodinger's Shell",
        "Description": "Insert a Chaotic Shell into the gun",
        "Function": unknownShell,
        "Self Use": False
    }

}

ITEM_ICONS = {
    "Beer": "🍺",
    "Cigarettes": "🚬",
    "Mag Glass": "🔍",
    "Handcuffs": "🔗",
    "Saw": "🪚",
    "Inverter": "🔄",
    "Med": "💊",
    "Pizza Slice": "🍕",
    "Adrenaline": "💉",
    "Vanity Mirror": "🪞",
    "Schrodinger's Shell": "⚫"
}

SHELL_ICONS = {
    "Live": "🔴",
    "Blank": "🔵",
    "Slug": "🟠",
    "Healing": "🟢",
    "Unknown": "⚫"
}

SHELL_STATUS = {
    "Live": "Danger",
    "Blank": "Safe",
    "Slug": "Danger",
    "Healing": "Safe",
    "Unknown": "Unknown"
}

ITEM_WEIGHTS = {
    "Beer": 20,        # Safe utility, keeps pacing fast
    "Inverter": 14,    # Fun mind-games, situational
    "Mag Glass": 12,   # Strong intel, slightly rarer
    "Med": 13,
    "Cigarettes": 10,  # Reliable 1 HP sustain
    "Pizza": 10,        # High-risk/high-reward heal
    "Handcuffs": 9,    # Turn denial (strong in 4-player)
    "Mirror": 9,
    "Saw": 8, # 2-damage burst (rarest)
    "Schrodinger's Shell": 1  
}

# Draw 1 item
def draw_item():
    item = choices(
        list(ITEM_WEIGHTS.keys()),
        weights=list(ITEM_WEIGHTS.values()),
        k=1
    )[0]
    return item

def create_item_bag(pool):
    bag = pool.copy()
    shuffle(bag)
    return bag

def draw_from_bag(bag, pool, count):
    drawn = []
    for _ in range(count):
        if not bag:
            bag.extend(pool)
            shuffle(bag)
        drawn.append(bag.pop())
    return drawn