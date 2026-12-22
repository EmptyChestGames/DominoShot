import random



BOT_CATEGORIES = {
    # --- The Original Squad & Lore ---
   "originals": [ "Jax", "Elena", "Vance", 
    "Soren", "Kira", "Milo", "Nadia", "Gideon", "Lyra", "Finn", "Isla", "Ronan", "Selene", "Dax", "Liora",
    "Cyrus", "Eira", "Jasper", "Kael", "Luna", "Orin", "Rhea", "Talon", "Vera", "Zane"],

    # --- Domino: Resonant Star --- 
    "resonantstars": ["Domino", "Amber Dawn", "Tom(Tenebris)", "Rose Hawkthorn", "Diamond Dawn", "Nega Dom", "Regular Guy",
    "Priamus", "Scientia", "Tempus", "Fors", "Joe", "Damien", "Starry", "Nega Rose", "Cory"],
    
    "mario":["Mario", "Luigi", "Princess Peach", "Bowser", "Yoshi","Toad", "Wario", "Waluigi", "Rosalina", "Daisy",
    "Donkey Kong", "Diddy Kong", "Bowser Jr.", "Kamek","King Boo", "Shy Guy", "Dry Bones", "Birdo"],

    "sonic": ["Sonic", "Tails", "Knuckles", "Shadow", "Amy Rose", "Dr. Eggman", "Metal Sonic", "Rouge", "Silver", "Blaze",
    "Cream", "Big the Cat", "Espio", "Vector", "Charmy","Omega", "Jet the Hawk", "Chaos"],

    "cod": ["Captain Price", "Ghost", "Soap", "Gaz", "Alex Mason","Frank Woods", "Jason Hudson", "Raul Menendez", "Viktor Reznov",
    "Vladimir Makarov", "General Shepherd", "Nikolai","Edward Richtofen", "Tank Dempsey", "Takeo Masaki",
    "Sergeant Foley", "Graves", "Alejandro"],
    
    # --- Bikini Bottom Crew ---
    "spongebob": ["Spongebob Squarepants", "Patrick Star", "Squidward Tentacles", "Mr. Krabs", "Plankton", "Sandy Cheeks", 
    "Gary the Snail", "Karen Plankton", "Larry the Lobster", "Pearl Krabs", "Mrs. Puff", "Bubble Bass", "Flying Dutchman"],
    
    # --- Classic Cartoons & Mystery Inc. ---
    "scoobydoo": ["Scooby-Doo", "Shaggy Rogers", "Velma Dinkley", "Daphne Blake", "Fred Jones", "Scrappy-Doo"],

    "classiccartoons": ["Marvin the Martian", "Bugs Bunny", "Daffy Duck", "Porky Pig", "Elmer Fudd", "Tweety Bird", 
    "Sylvester the Cat", "Yosemite Sam", "Foghorn Leghorn"],

    
    # --- Rick and Morty ---
    "rickandmorty": ["Rick Sanchez", "Morty Smith", "Summer Smith", "Beth Smith", "Jerry Smith", "Birdperson", "Squanchy", 
    "Mr. Meeseeks", "Mr. Poopybutthole", "Tammy Guetermann", "Abradolf Lincler", "Krombopulos Michael", "Unity", "Evil Morty"], 
    
    # --- Scott Pilgrim ---
    "scottpilgrim": [ "Scott Pilgrim", "Ramona Flowers", "Knives Chau", "Stephen Stills", "Gideon Graves", "Envy Adams", 
    "Wallace Wells", "Todd Ingram", "Roxy Richter", "Lucas Lee", "Matthew Patel", "The Katayanagi Twins"], 
    
    # --- US Presidents ---
    "uspresidents": ["George Washington", "Abraham Lincoln", "Thomas Jefferson", "Benjamin Franklin", "Alexander Hamilton", 
    "John Adams", "James Madison", "James Monroe", "Andrew Jackson", "Martin Van Buren", "William Henry Harrison", "John Tyler", "James K. Polk", "Zachary Taylor", "Millard Fillmore"],
    
    # --- Supernatural ---
    "supernatural": ["Sam Winchester", "Dean Winchester", "Castiel", "Crowley", "Bobby Singer", "Lucifer Morningstar", 
    "Rowena MacLeod", "Jack Kline", "Charlie Bradbury", "Kevin Tran", "Gabriel", "Metatron", "Amara", "Abaddon"],
    
    # --- Marvel Multiverse & Rivals Roster ---
    "marvel": ["Luna Snow", "Emma Frost", "Bucky Barnes", "Thor", "Tony Stark", "Steve Rogers", "Natasha Romanoff", 
    "Bruce Banner", "Clint Barton", "Wanda Maximoff", "Vision", "Peter Parker", "Stephen Strange", "T'Challa", 
    "Carol Danvers", "Scott Lang", "Sam Wilson", "Nick Fury", "Loki", "Thanos", "Jeff the Land Shark", "Magik", "Galacta"],

    # --- Culinary Legends & Fast-Food Royalty ---
    "food" : ["Gordon Ramsay", "Guy Fieri", "Bobby Flay", "Julia Child", "Chef Boyardee", 
    "Ronald McDonald", "The Burger King", "Wendy", "Colonel Sanders", "Grimace", 
    "The Noid", "Swedish Chef", "Remy the Rat", "Sanji", "Salt Bae"],

    # --- Breaking Bad ---
    "breakingbad": ["Walter White", "Jesse Pinkman", "Saul Goodman", 
    "Gustavo Fring", "Hank Schrader", "Mike Ehrmantraut", "Tuco Salamanca", 
    "Badger", "Skinny Pete", "Lalo Salamanca"],

    # --- GTA --- 
    "gta": ["CJ", "Trevor Philips", "Michael De Santa", "Franklin Clinton", 
    "Lester Crest", "Tommy Vercetti", "Niko Bellic", "Big Smoke", 
    "Lamont Davis", "Kent Paul"],

    # --- Anime ---
    "anime": ["Goku", "Naruto Uzumaki", "Monkey D. Luffy", "Saitama", 
    "Light Yagami", "Levi Ackerman", "Roronoa Zoro", "Kakashi Hatake", 
    "Satoru Gojo", "Eren Yeager"],

    "mgs": ["Solid Snake", "Big Boss", "Revengeance Raiden", "Revolver Ocelot", 
    "Kazuhira Miller", "Quiet", "Psycho Mantis", "Sniper Wolf", 
    "Liquid Snake", "Solidus Snake"],

    "aimodels": ["ChatGPT", "Gemini", "Claude", "Grok", "Deepseek", "Kimi", 
    "Llama", "Copilot", "Mistral", "Perplexity", "Muse", "Qwen",
    "Meta AI", "Poe", "Pi", "Le Chat", "Bard"],

    "minecraft": ["Steve","Alex","Creeper","Enderman","Wither","Warden","Ender Dragon",
    "Zombie","Skeleton","Spider","Witch","Blaze","Ghast","Piglin Brute","Iron Golem",
    "Elder Guardian","Shulker","Evoker","Vindicator","Ravager","Villager","Phantom",
    "Slime","Magma Cube","Hoglin","Strider","Axolotl", "Allay","Breeze","Herobrine"],


    "futurama": ["Fry", "Bender", "Leela", "Zoidberg", "Professor Farnsworth",
    "Amy Wong", "Hermes Conrad", "Zapp Brannigan", "Kif Kroker",
    "Mom", "Nibbler", "Calculon", "Robot Devil", "Roberto",
    "Scruffy", "Morbo", "Lrrr", "Hypnotoad"],

    "familyguy": ["Peter Griffin", "Lois Griffin", "Stewie Griffin", 
    "Brian Griffin","Chris Griffin", "Meg Griffin", "Quagmire", 
    "Cleveland Brown","Joe Swanson", "Carter Pewterschmidt", "Herbert", 
    "Mayor West","Ernie the Giant Chicken", "Evil Monkey", "Consuela", "Bruce",
    "Mort Goldman", "Dr. Hartman"
]
    
}

''' Easy Full List Repaste: Originals, Anime, Resonant Stars, Mario, Sonic, COD, Spongebob,
                      Scooby Doo, Classic Cartoons, Rick And Morty, Scott Pilgrim, US Presidents,
                      Supernatural, Marvel, Food, Breaking Bad, GTA, MGS, AI Models,
                      Minecraft, Futurama, Family Guy
'''
allowed_categories = set()

with open("Config.txt", "r") as f:
    for line in f:
        line = line.strip()
        if line.startswith("AllowedCategories="):
            raw = line.split("=", 1)[1].strip()
            if raw.upper() != "ALL" and raw != "":
                allowed_categories = {c.strip().lower().replace(" ", "") for c in raw.split(",")}


BOT_NAMES = []
LOADED_CATEGORIES = []

def resetBotNames():
    global BOT_NAMES
    global LOADED_CATEGORIES
    
    BOT_NAMES.clear()
    LOADED_CATEGORIES.clear()
    for category in allowed_categories:
        try: 
            BOT_NAMES += BOT_CATEGORIES[category]
            LOADED_CATEGORIES.append(category)
        except KeyError:
            print(f'NameError: {category} is not a valid Name Category, and will not be loaded ')
    print(f"Loaded Name Categories: {LOADED_CATEGORIES}")
    print(f"Total Names: {len(BOT_NAMES)}")




def drawBotName():
    try:
        random.shuffle(BOT_NAMES)
        return BOT_NAMES.pop(random.randint(0, len(BOT_NAMES) - 1))
    except ValueError:
        return f"Bot #{random.randint(1, 10000)} "
    