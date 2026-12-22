from time import sleep
from random import randint
from classes import Bot

def gameloop(players, shotgun):
    survivors = len(players)
    while True:
        if survivors == 1:
            break
        preRound(players, shotgun)
        survivors = round(players, shotgun)
    print(f"Winner: {players[0].name}\nCash Prize: 5 Bazillion Domino Bucks!")

# Set up shotgun, and display player stats
def preRound(players, shotgun):
    load = shellLoadouts[randint(0,12)].copy()
    print(f"Load: {load} ")
    shotgun.loadShotgun(load)
    for p in players:
        p.getItems()
        p.handCuffed = False
        print(f"{p.name}: {p.displayHealth()}\n{p.displayInventory()}")
    input("Press Anything to Continue")
    return

# Loop until shotgun runs out of shells
def round(players, shotgun):
    while not shotgun.isEmpty():
        players[:] = [p for p in players if not p.health < 1]
        passTurn = turn(players[0], players, shotgun)
        if passTurn:
            turnManager(players)
    return len(players)
    # Starts with the player with the lowest turn value
    # When their turn ends, pass to next player
    # If the shotgun ends on a blank to the face, keep player's turn
    # Else, pass to the next player on the next turn

# Loops until the Player either shoots someone or gets shot
def turn(player, players, shotgun):

    if player.handCuffed:
        print(f"{player.name} is Handcuffed! Turn Skipped")
        player.handCuffed = False
        sleep(3)
        return True

    print(f"{player.name}'s turn")
    while not shotgun.isEmpty():
        target = choiceScreen(player, players, shotgun)
        choiceDisplay(player, target)
        sleep(3)
        self = (target == player)
        continues = shotgun.useShell(target, player)
        if not continues or not self:
            break
        return False
    # If Item is used, resume turn
    # If Blank to Face, resume turn
    # Else, end turn
    return True

def turnManager(players):
    players.append(players.pop(0))

def choiceScreen(player, players, shotgun):
    if isinstance(player, Bot):
        return players[player.targetDecision(shotgun, players)]
    while True:
        print("Select an Option")
        print("[0]: Shotgun")
        print("[1]: Item")
        print(f"Items: {player.displayInventory()}")
        print(f"Health: {player.displayHealth()}")
        print(f"Enemies")
        for p in [p for p in players if p != player]:
            print(f"\t-{p.name}: {p.displayHealth()}({p.displayInventory()})")
        selection = inputValidation(list(range(2)))
        if selection == 0:
            shotChoice = targetScreen(player, players)
            break
        elif selection == 1:
            useItemScreen(player, players, shotgun)

    return shotChoice

def targetScreen(player, players):
    index = 0
    print("Pick a Target")
    for p in players:
        if p == player:
            print(f"[{index}]Self")
            
        else:
            print(f"[{index}]{p.name}")
        index += 1
    selection = inputValidation(list(range(4)))
    return players[selection]

def useItemScreen(player, players, shotgun):
    index = 0
    for i in player.inventory:
        print(f"[{index}]{i.name}: {i.description}")
        index += 1
    selection = inputValidation(list(range(len(player.inventory))))
    item = player.inventory[selection]
    if item.selfUse:
        item.function(player, shotgun=shotgun)
        player.inventory.remove(item)
    else:
        item.function(player, shotgun=shotgun, target=targetScreen(player, [ p for p in players if p != player  ]))
        player.inventory.remove(item)
    return




def choiceDisplay(player, target):
    if player == target:
        print(f"{player.name} aimed at themselves")
    else:
        print(f"{player.name} aimed at {target.name}")

def shotgunSetup():
    return

shellLoadouts = {
    # Small / Early rounds (fast tension)
    0: ["Blank", "Live"],
    1: ["Blank", "Blank", "Live"],
    2: ["Blank", "Live", "Live"],
    3: ["Blank", "Blank", "Live", "Live"],
    4: ["Blank", "Blank", "Blank", "Live"],

    # Mid rounds (classic 4–6 shell mind games)
    5: ["Blank", "Live", "Live", "Live"],
    6: ["Blank", "Blank", "Blank", "Live", "Live"],
    7: ["Blank", "Blank", "Live", "Live", "Live"],
    8: ["Blank", "Blank", "Blank", "Live", "Live", "Live"],
    9: ["Blank", "Blank", "Blank", "Blank", "Live", "Live"],

    # Big / Chaotic rounds (7–8 shells)
    10: ["Blank", "Blank", "Blank", "Blank", "Live", "Live", "Live"],
    11: ["Blank", "Blank", "Blank", "Live", "Live", "Live", "Live"],
    12: ["Blank", "Blank", "Blank", "Blank", "Live", "Live", "Live", "Live"],
}


def inputValidation(choices):
    while True:
        try:
            choice = int(input("Select an Option: "))
            if choice in choices:
                return choice
        except ValueError:
           print("Invalid Value")
    