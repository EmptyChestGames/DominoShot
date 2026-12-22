from dependencies import *
from names import drawBotName
from names import resetBotNames

version = "DominoShot v0.7-Cuffs"


resetBotNames()

shotgun = []
players = []

def main():
    while True:
        title_screen(f"{version}\n\t2026 ECG Studios")
        print(format_row("[0]🎯 Play"))
        print(format_row("[1]🤖 Watch Bots"))
        print(format_row("[2]😢 Quit"))
        selection = inputValidation(range(3))
        if selection == 0:
            players.append(Player(input("Enter a Name: ")))
            players.append(Bot(drawBotName()))
            players.append(Bot(drawBotName()))
            players.append(Bot(drawBotName()))
            gameloop(players, Shotgun())
        elif selection == 1: 
            players.append(Bot(drawBotName()))
            players.append(Bot(drawBotName()))
            players.append(Bot(drawBotName()))
            players.append(Bot(drawBotName()))
            gameloop(players, Shotgun())
        elif selection == 2:
            break
    print("Goodbye!")
main()