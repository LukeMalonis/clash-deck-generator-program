import random
#Each deck gets 2 Spells, 2 ground targeting troops, 1 Building, 1 Tank / Building attacker, and 2 air targeting troops
spells = ["Zap", "Freeze", "Rage", "Earthquake", "Log", "Royal Delivery", "Snowball", "Arrows", "Fireball", "Rocket", "Mirror", "Barbarian Barrel",
          "Goblin Curse", "Goblin Barrel", "Tornado", "Clone", "Void", "Poison", "Lightning", "Graveyard"]
buildingAttackers = ["Hog Rider", "Giant", "Royal Hogs", "Skeleton Barrel", "Royal Giant", "Ice Golem", "Suspicious Bush", "Elixer Golem", "Battle Ram",
                     "Wall Breakers", "Rune Giant", "Balloon", "Goblin Giant", "Electro Giant", "Golem", "Ram Rider", "Lava Hound", "Goblinstein"]
groundTargeters = ["Knight", "Bomber", "Golden Knight", "Skeletons", "Goblins", "berserker", "Barbarians", "Elite Barbarians", "Royal Recruits", "Mini Pekka",
                   "Valkyrie", "Battle Healer", "Goblin Demolisher", "Skeleton Army", "Guards", "Dark Prince", "Prince", "Bowler", "Cannon Cart", "Giant Skeleton",
                   "Pekka", "Miner", "Royal Ghost", "Bandit", "Fisherman", "Lumberjack", "Night Witch", "Goblin Machine", "Sparky", "Mega Knight", "Skeleton King",
                   "Mighty Miner", "Monk", "Boss Bandit"]

airTargeters = ["Musketeer", "Baby Dragon", "Hunter", "Ice Spirit", "Archer Queen", "Fire Spirit", "Electro Spirit", "Spear Goblins", "Bats", "Archers", "Minions",
                "Goblin Gang", "Firecracker", "Skeleton Dragons", "Minion Horde", "Rascals", "Heal Spirit", "Mega Minion", "Dart Goblin", "Flying Machine", "Zappies",
                "Furnace", "Wizard", "Three Musketeers", "Witch", "Electro Dragon", "Executioner", "Princess", "Ice Wizard", "Inferno Dragon", "Electro Wizard",
                "Phoenix", "Magic Archer", "Mother Witch", "Spirit Empress", "Little Prince"]
buildings = ["cannon", "Tesla", "Bomb Tower", "Xbow", "Mortar", "Goblin Cage", "Barbarian Hut", "Tombstone", "Goblin Hut", "Inferno Tower", "Elixir Collector", "Goblin Drill"]
champions = ["Archer Queen", "Little Prince", "Skeleton King", "Golden Knight", "Mighty Miner", "Monk", "Goblinstein", "Boss Bandit"]



# Lists of viable decks
logbait = ["Knight", "Goblin Barrel", "Princess", "Goblin Gang", "Ice Spirit", "Inferno Tower", "Rocket", "Log"]
rg_fishboy = ["Royal Giant", "Hunter", "Skeletons", "Monk", "Electro Spirit", "Fireball", "Log", "Fisherman"]
evo_pekka_gob_giant = ["Goblin Giant", "Pekka", "Goblin Machine", "Electro Wizard", "Goblin Curse", "Bomber", "Arrows", "Rage"]
giant_bowler_graveyard = ["Witch", "Snowball", "Graveyard", "Giant", "Bowler", "Minions", "Guards", "Arrows"]
hog_cycle = ["Cannon", "Skeletons", "Hog Rider", "Musketeer", "Fireball", "Ice Golem", "Ice Spirit", "Log"]
piggies_cycle = ["Ice Spirit", "Cannon", "Royal Hogs", "Archer Queen", "Earthquake", "Skeletons", "Royal Delivery", "Log"]
xbox_cycle = ["Archers", "Tesla", "Xbow", "Knight", "Fireball", "Skeletons", "Electro Spirit", "Log"]
hog_firecracker_cycle = ["Firecracker", "Cannon", "Hog Rider", "Mighty Miner", "Earthquake", "Skeletons", "Electro Spirit", "Log"]
ram_rider_cycle = ["Furnace", "Zap", "Ram Rider", "Boss Bandit", "Spirit Empress", "Goblin Curse", "Skeletons", "Barbarian Barrel"]
hog_valk_nado = ["Executioner", "Valkyrie", "Hog Rider", "Rocket", "Goblins", "Tornado", "Ice Spirit", "Log"]
gs_berserker_gobhut = ["Furnace", "Zap", "Graveyard", "Giant Skeleton", "Berserker", "Goblin Curse", "Minions", "Goblin Hut"]
lumber_loon = ["Bomber", "Knight", "Balloon", "Lumberjack", "Baby Dragon", "Tornado", "Electro Spirit", "Freeze"]
lh_miner = ["Barbarians", "Zap", "Lava Hound", "Miner", "Spirit Empress", "Goblin Curse", "Minions", "Barbarian Barrel"]
golem_lj_edragon = ["Lumberjack", "Electro Dragon", "Golem", "Prince", "Minions", "Tornado", "Barbarian Barrel", "Elixir Collector"]
golem_beatdown = ["Lumberjack", "Baby Dragon", "Golem", "Night Witch", "Mega Minion", "Lightning", "Tornado", "Barbarian Barrel"]
goblin_drill_tesla = ["Goblin Drill", "Tesla", "Goblin Demolisher", "Knight", "Skeletons", "Fire Spirit", "Poison", "Log"]
mortar_skeleton_king = ["Mortar", "Bats", "Miner", "Skeleton King", "Cannon Cart", "Goblin Gang", "Spear Goblins", "Arrows"]
aq_bridge_spam = ["Battle Ram", "Archer Queen", "Elite Barbarians", "Royal Ghost", "Bandit", "Magic Archer", "Heal Spirit", "Barbarian Barrel"]
pekka_bridge_spam = ["Zap", "Pekka", "Magic Archer", "Battle Ram", "Bandit", "Poison", "Royal Ghost", "Electro Wizard"]
lava_loon = ["Valkyrie", "Inferno Dragon", "Lava Hound", "Zap", "Balloon", "Fireball", "Guards", "Skeleton Dragons"]
musketeer_loon_cycle = ["Skeletons", "Musketeer", "Ice Golem", "Miner", "Barbarian Barrel", "Bomb Tower", "Balloon", "Snowball"]
wb_cycle = ["Wall Breakers", "Cannon", "Miner", "Mighty Miner", "Poison", "Skeletons", "Minions", "Log"]
egiant_bridge_spam = ["Inferno Dragon", "Goblin Cage", "Electro Giant", "Mother Witch", "Lightning", "Bomber", "Golden Knight", "Tornado"]
piggies_recruits = ["Royal Recruits", "Goblin Cage", "Arrows", "Flying Machine", "Royal Hogs", "Zappies", "Barbarian Barrel", "Golden Knight"]
gob_giant_sparky = ["Goblin Giant", "Zap", "Sparky", "Rage", "Mother Witch", "Dark Prince", "Heal Spirit", "Mini Pekka"]
boss_bandit_bridge_spam = ["Battle Ram", "Furnace", "Rage", "Skeletons", "Goblin Curse", "Barbarian Barrel", "Spirit Empress", "Boss Bandit"]
skeleton_barrel_recruits = ["Skeleton Barrel", "Wall Breakers", "Goblin Gang", "Guards", "Dart Goblin", "Royal Recruits", "Arrows", "Mighty Miner"]
graveyard_goblinstein = ["Knight", "Cannon", "Graveyard", "Poison", "Ice Wizard", "Goblinstein", "Guards", "Barbarian Barrel"]

#Making hashmap of decks
decks_dict = {}
decks_dict["Logbait"] = logbait
decks_dict["Royal Giant Fishboy"] = rg_fishboy
decks_dict["Evo Pekka Goblin Giant"] = evo_pekka_gob_giant
decks_dict["Giant Bowler Graveyard"] = giant_bowler_graveyard
decks_dict["Hog 2.6"] = hog_cycle
decks_dict["Royal Hogs Cycle"] = piggies_cycle
decks_dict["X-Bow"] = xbox_cycle
decks_dict["Hog Rider Firecracker Cycle"] = hog_firecracker_cycle
decks_dict["Ram Rider 3.5 Cycle"] = ram_rider_cycle
decks_dict["Hog Valk Nado"] = hog_valk_nado
decks_dict["Giant Skeleton Berserker GobHut"] = gs_berserker_gobhut
decks_dict["Lumber Loon"] = lumber_loon
decks_dict["Lava Hound Miner"] = lh_miner
decks_dict["Golem Lumberjack E-Dragon"] = golem_lj_edragon
decks_dict["Golem Beatdown"] = golem_beatdown
decks_dict["Goblin Drill Tesla"] = goblin_drill_tesla
decks_dict["Mortar Skeleton King"] = mortar_skeleton_king
decks_dict["Archer Queen Bridge Spam"] = aq_bridge_spam
decks_dict["Pekka Bridge Spam"] = pekka_bridge_spam
decks_dict["Lava Loon"] = lava_loon
decks_dict["Musketeer Loon Cycle"] = musketeer_loon_cycle
decks_dict["Wall Breakers Cycle"] = wb_cycle
decks_dict["Electro Giant Bridge Spam"] = egiant_bridge_spam
decks_dict["Piggies Recruits"] = piggies_recruits
decks_dict["Goblin Giant Sparky"] = gob_giant_sparky
decks_dict["Boss Bandit Bridge Spam"] = boss_bandit_bridge_spam
decks_dict["Skeleton Barrel Recruits"] = skeleton_barrel_recruits
decks_dict["Graveyard Goblinstein"] = graveyard_goblinstein



def get_randomized_deck():
    has_champion = False
    deck = []
    while(len(deck) < 2):
        random_value = random.choice(spells)
        while(random_value in deck or (has_champion == True and random_value in champions)):
            random_value = random.choice(spells)
        if(random_value in champions):
            has_champion = True
        deck.append(random_value)

    while(len(deck) < 4):
        random_value = random.choice(groundTargeters)
        while(random_value in deck or (has_champion == True and random_value in champions)):
            random_value = random.choice(groundTargeters)
        if(random_value in champions):
            has_champion = True
        deck.append(random_value)

    while(len(deck) < 5):
        random_value = random.choice(buildingAttackers)
        while(has_champion == True and random_value in champions):
            random_value = random.choice(buildingAttackers)
        if(random_value in champions):
            has_champion = True
        deck.append(random_value)

    while(len(deck) < 6):
        random_value = random.choice(buildings)
        deck.append(random_value)
    while(len(deck) < 8):
        random_value = random.choice(airTargeters)
        while(random_value in deck or (has_champion == True and random_value in champions)):
            random_value = random.choice(airTargeters)
        if(random_value in champions):
            has_champion = True
        deck.append(random_value)

    deck.sort()
    return deck


def get_random_good_deck():
    deck = []
    random_key = random.choice(list(decks_dict.keys()))
    deck = decks_dict[random_key].copy()  # Make a copy of the list
    return deck, random_key


def format_deck(deck_list):
    """Converts a list of cards into a nicely formatted string"""
    return "\n".join(deck_list)  # Simple version: one card per line


# NEW FUNCTION ADDED: Convert card names to image filenames
def get_card_image_filename(card_name):
    """Converts card name to corresponding PNG filename"""
    # Convert to lowercase, replace spaces with underscores, add .png extension
    return card_name.lower().replace(" ", "_") + ".png"

