from time import sleep
from random import randint
from classes import Bot
import os
from subprocess import run
import pygame
from classes import SFX
from ui import Colors
from classes import ITEM_ICONS
from helper_functions import inputValidation
from classes import Account

def gameloop(players, shotgun, mode="Players"):
    musicSetting()
    turn = 1
    survivors = {"length": len(players), "dead": []}
    while True:
        if survivors.get("length") == 1:
            break
        preRound(players, survivors.get("dead"), shotgun, turn, mode)
        survivors = round(players,survivors.get("dead"), shotgun)
        turn += 1
    SFX["music"].stop()
    print("===================================")
    players[0].position = "1st"
    if isinstance(players[0], Account):
        players[0].updateAchievements("wins")
        players[0].updateAchievements("matches_played")
    print(f"{Colors.BOLD}{Colors.GREEN}WINNER{Colors.RESET}: {players[0].name} \n\n{Colors.YELLOW}Cash Prize{Colors.RESET}: 5 Bazillion Domino Bucks!")
    print("Deceased")
    survivors.get("dead").reverse()
    index = 2
    for p in survivors.get("dead"):
        p.position = get_ordinal(index)
        print(f"{p.position}- {p.name}(Killed by {p.killedBy})")
        index += 1
        if isinstance(p, Account):
            p.updateAchievements("matches_played")
    print("===================================")
    SFX["victory"].play()
    input("Press Enter to Continue")
    players.extend(survivors.get("dead"))
    print("===================================")
    print(f"\n{Colors.YELLOW}Accolades{Colors.RESET}\n")
    print("\t--- Combat ---\n")
    players.sort(key=lambda p: p.kills, reverse=True)
    print(f"Killer: {players[0].name} ({players[0].kills} kill(s))")
    players.sort(key=lambda p: p.selfDamage, reverse=True)
    print(f"Masochist: {players[0].name} ({players[0].selfDamage} time(s) self hurt)")
    players.sort(key=lambda p: p.damageDealt, reverse=True)
    print(f"Sadist: {players[0].name} ({players[0].damageDealt} dmg dealt)")
    players.sort(key=lambda p: p.timesShot, reverse=True)
    print(f"Shooter: {players[0].name} ({players[0].timesShooting} time(s) using the shotgun)")
    players.sort(key=lambda p: p.timesShot, reverse=True)
    print(f"Bullet Sponge: {players[0].name} ({players[0].timesShot} time(s) shot)")
    players.sort(key=lambda p: p.timesNearDeath, reverse=True)
    print(f"Cheetah: {players[0].name if players[0].timesNearDeath > 0 else "Nobody"} ({players[0].timesNearDeath} time(s) nearly dying)")
    print("\n\t--- Items ---\n")
    players.sort(key=lambda p: p.timesSmoked, reverse=True)
    print(f"Smoker: {players[0].name if players[0].timesSmoked > 0 else "Nobody"} ({players[0].timesSmoked} time(s) smoking)")
    players.sort(key=lambda p: p.timesDrunk, reverse=True)
    print(f"Drinker: {players[0].name if players[0].timesDrunk > 0 else "Nobody"} ({players[0].timesDrunk} time(s) drinking)")
    players.sort(key=lambda p: p.timesEaten, reverse=True)
    print(f"Italian: {players[0].name if players[0].timesEaten > 0 else "Nobody"} ({players[0].timesEaten} time(s) eating pizza)")
    players.sort(key=lambda p: p.inverts, reverse=True)
    print(f"Playmaker: {players[0].name if players[0].inverts > 0 else "Nobody"} ({players[0].inverts} time(s) inverting shells)")
    players.sort(key=lambda p: p.saws, reverse=True)
    print(f"Carpenter: {players[0].name if players[0].saws > 0 else "Nobody"} ({players[0].saws} time(s) sawing)")
    players.sort(key=lambda p: p.cuffs, reverse=True)
    print(f"Sheriff: {players[0].name if players[0].cuffs > 0 else "Nobody"} ({players[0].cuffs} time(s) arresting)")
    players.sort(key=lambda p: p.reflects, reverse=True)
    print(f"Condemner: {players[0].name if players[0].reflects > 0 else "Nobody"} ({players[0].reflects} time(s) flashing the mirror)")
    players.sort(key=lambda p: p.pops, reverse=True)
    print(f"Addict: {players[0].name if players[0].pops > 0 else "Nobody"} ({players[0].pops} time(s) taking pills)")
    players.sort(key=lambda p: p.checks, reverse=True)
    print(f"Detective: {players[0].name if players[0].checks > 0 else "Nobody"} ({players[0].checks} time(s) investigating the chamber)")

    print("===================================")
    input("Press Enter to Continue")
    for p in players:
        if not isinstance(p, Bot):
            score = calculateScore(p)
            xp = 25 + (score + p.selfDamage * 5)
            print("===================================")
            print(f"Your Score: {score}\n")
            print(f"Position: {p.position}(+{positionReward(p)})")
            print(f"Kills: {p.kills}(+{p.kills * 15})")
            print(f"DMG: {p.damageDealt}(+{p.damageDealt * 3})")
            print(f"Self Hits: {p.selfDamage}(-{p.selfDamage * 5})")
            print(f"\nYour Rank:{getRank(score)}")
            print("===================================")
            print(f"XP: +{xp}")
            p.addXP((xp))
            input("Press Enter to Continue")

    players.clear()

def calculateScore(p):
    score = 0
    score += p.kills * 15
    score += p.damageDealt * 3
    score += positionReward(p)
    score -= p.selfDamage * 5
    return score

def positionReward(p):
    if p.position == "1st":
        return 50
    if p.position == "2nd":
        return 15
    if p.position == "3rd":
        return 5
    else:
        return 0

def getRank(score):
    if score <= 15:
        return "F"
    elif score <= 35:
        return "D"
    elif score <= 55:
        return "C"
    elif score <= 75:
        return "B"
    elif score <= 95:
        return "A"
    else:
        return "S"

def getAccolade(players, title):
    players.sort(key=lambda p: p.timesShooting, reverse=True)

# Set up shotgun, and display player stats
def preRound(players, deadPlayers, shotgun, turn, mode):
    clear_terminal()
    load = shellLoadouts[randint(0,20)].copy()
    shotgun.loadShotgun(load)
    SFX["load"].play()
    print("========================")
    print(f"\tRound {turn}")
    print("========================")
    print(f"Load: {shotgun.showLoad()} ")
    shotgun.shuffleShells()
    for p in players:
        p.getItems()
        p.handCuffed = False
        if not isinstance(p, Bot) and mode != "Multiplayer":
            print(f"{Colors.YELLOW}{p.name}(You): {p.displayHealth()}\n{p.displayInventory()}{Colors.RESET}")
        else:
            print(f"{p.name}: {p.displayHealth()}\n{p.displayInventory()}")
    for p in deadPlayers:
        print(f"{Colors.GRAY}{p.name}(Deceased){Colors.RESET}")
    if mode == "Bots":
        sleep(3)
        return
    sleep(5)
    return

def get_ordinal(n):
  if 11 <= (n % 100) <= 13:
    suffix = "th"
  else:
    suffix = {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
  return f"{n}{suffix}"

# Loop until shotgun runs out of shells
def round(players, deadplayers, shotgun):
    while not shotgun.isEmpty() and len(players) > 1:
        clear_terminal()
        deadplayers.extend(p for p in players if p.health < 1)
        players[:] = [p for p in players if p.health >= 1]
        passTurn = turn(players[0], players, shotgun)
        if passTurn:
            turnManager(players)
    deadplayers.extend(p for p in players if p.health < 1)
    players[:] = [p for p in players if p.health >= 1]
    return {"length": len(players), "dead": deadplayers}
    # Starts with the player with the lowest turn value
    # When their turn ends, pass to next player
    # If the shotgun ends on a blank to the face, keep player's turn
    # Else, pass to the next player on the next turn

def clear_terminal():
    run('cls' if os.name == 'nt' else 'clear', shell=True)
    print("\033[3J\033[H\033[2J", end="", flush=True)

# Loops until the Player either shoots someone or gets shot
def turn(player, players, shotgun):
    if len(players) == 1:
        return False
    if player.handCuffed:
        print(f"{player.name} is Handcuffed! Turn Skipped")
        player.handCuffed = False
        sleep(3)
        return True

    print(f"{Colors.BOLD}{Colors.RED}{player.name}'s turn{Colors.RESET}")
    sleep(1)
    while not shotgun.isEmpty():
        target = choiceScreen(player, players, shotgun)
        if target == "self_hurt":
            return True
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
        startingHP = player.health
        player.preChoiceItems(shotgun)
        if startingHP > player.health:
            return "self_hurt"
        elif startingHP < player.health:
            startingHP = player.health
        target = player.targetDecision(shotgun, players)
        if target != player:
            player.postChoiceItems(shotgun, target)
        return target
    while True:
        startingHP = player.health
        clear_terminal()
        print(f"Select an Option, {player.name}")
        print(f"[0]: Shotgun")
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
            if startingHP > player.health:
                return "self_hurt"
            elif startingHP < player.health:
                startingHP = player.health

    return shotChoice

def targetScreen(player, players, mode="Shoot"):
    index = 0
    if mode == "Handcuff":
        targets = [ p for p in players if not p.handCuffed ]
    else:
        targets = players
    print("Pick a Target")
    for p in targets:
        if p == player:
            print(f"[{index}]Self")
            
        elif not player.forcedSelf or mode == "Handcuff":
            print(f"[{index}]{p.name}")
        index += 1
    if player.forcedSelf:
        selection = inputValidation(list(range(1)))
    else:
        selection = inputValidation(list(range(len(targets))))
    return targets[selection]

def useItemScreen(player, players, shotgun):
    index = 0
    for i in player.inventory:
        print(f"[{index}]{ITEM_ICONS.get(i.name)}: {i.description}")
        index += 1
    print(f"[{index}]: Leave")
    selection = inputValidation(list(range(len(player.inventory) + 1)))
    if selection == len(player.inventory):
        return
    item = player.inventory[selection]
    if item.selfUse:
        item.function(player, shotgun=shotgun)
        player.inventory.remove(item)
    else:
        item.function(player, shotgun=shotgun, target=targetScreen(player, [ p for p in players if p != player ], mode="Handcuff"))
        player.inventory.remove(item)
    return




def choiceDisplay(player, target):
    SFX['aim'].play()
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

    # Special Shell Rounds
    13: ["Blank", "Blank", "Blank", "Live", "Live", "Slug"],
    14: ["Healing", "Blank", "Blank", "Live", "Live", "Live"],
    15: ["Healing", "Blank", "Blank", "Live", "Live", "Slug"],
    16: ["Healing", "Healing", "Blank", "Live", "Slug", "Slug"],
    17: ["Healing", "Blank", "Blank", "Live", "Slug", "Slug"],
    18: ["Healing", "Slug"],
    19: ["Blank", "Live", "Healing", "Slug"],
    20: ["Slug", "Slug", "Blank"]
}   


def musicSetting():
    with open("Config.txt", "r") as f:
        for line in f:
            line = line.strip()
            if line.startswith("EnableMusic="):
                raw = line.split("=", 1)[1].strip()
                if raw == "True":
                    SFX["music"].set_volume(0.5)
                    SFX["music"].play(10000)
    