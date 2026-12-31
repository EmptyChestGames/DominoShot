from dependencies import *
from names import drawBotName
from names import resetBotNames
from names import loadCategories
import os
import random
import pickle
import atexit
import math

version = "DominoShot v1.0"

SAVE_FILE = "account.pkl"


    


def save_account(save, state):
    with open(save, "wb") as f:
        pickle.dump(state, f)

def load_account(save):
    if os.path.exists(save):
        with open(save, "rb") as f:
            return pickle.load(f)
    return None

def delete_account(save):
    if os.path.exists(save):
        os.remove(save)

account = load_account(SAVE_FILE)
if account == None:
    account = Account()

if len(account.achievements) == 0:
    account.initializeAchievements()

def quitSave():
    save_account(SAVE_FILE, account)

atexit.register(quitSave)








shotgun = []
players = []



def main():
    global account
    account.resetGameStats()
    while True:
        loadCategories()
        resetBotNames()
        title_screen(f"{version}\n\t2026 ECG Studios")
        print(f"Welcome back {account.name}")
        print(format_row("[0]🎯 Play"))
        print(format_row("[1]🤖 Watch Bots"))
        print(format_row("[2]🛋️ Local Multiplayer"))
        print(format_row("[3]👤 Account"))
        print(format_row("[4]📜 Credits"))
        print(format_row("[5]🗂️ Reload Config"))
        print(format_row("[6]😢 Quit"))
        selection = inputValidation(range(7))
        if selection == 0:
            print(format_row("[0] 2 Player"))
            print(format_row("[1] 3 Player"))
            print(format_row("[2] 4 Player"))
            print(format_row("[3] 5 Player"))
            print(format_row("[4] 6 Player"))
            selection = inputValidation(range(6))
            starting_hp = randint(3, 5)
            account.maxHealth = starting_hp
            account.health = starting_hp
            players.append(account)
            for i in range(selection + 1):
                players.append(Bot(drawBotName(), health=starting_hp))
            gameloop(players, Shotgun())
        elif selection == 1: 
            print(format_row("[0] 2 Player"))
            print(format_row("[1] 3 Player"))
            print(format_row("[2] 4 Player"))
            print(format_row("[3] 5 Player"))
            print(format_row("[4] 6 Player"))
            selection = inputValidation(range(5))
            starting_hp = random.randint(3,5)
            for i in range(selection + 2):
                players.append(Bot(drawBotName(), starting_hp))
            gameloop(players, Shotgun(), "Bots")
            account.updateAchievements("bot_matches_watched")
            print("Thanks for watching, here's some XP!")
            account.addXP(10)
            input("Press Enter to Continue")
        elif selection == 2:
             print(format_row("[0] 2 Players"))
             print(format_row("[1] 3 Players"))
             print(format_row("[2] 4 Players"))
             selection = inputValidation(range(3))
             starting_hp = random.randint(3,5)
             players.append(Player(account.name, health=starting_hp))
             for i in range(selection + 1):
                 players.append(Player(input(f"Player {i + 2}, enter a name:"), health=starting_hp))
             gameloop(players, Shotgun(), "Multiplayer")
        elif selection == 3:
            account.accountSettings()
        elif selection == 4:
            title_screen(version)
            print("\tCreated by ECG Studios")
            print("\tDesigner: FB Domi")
            print("\tProducer: FB Domi")
            print("\tMade with Assistance from: Gemini 4 Helium")
            print("\tSound Credits:TBD")
            print("====================================")
            input("Press anything to Continue")
        elif selection == 5:
            loadCategories()
        elif selection == 6:
            break
    print("Goodbye!")
main()