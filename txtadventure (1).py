import random
# Importing random for future use.
print("Welcome to TXT Adventure!")
print("A map will be generated with tiles of -,=,\,_, and ~")
print("Enemies will also arrive, with !, &, $, in ascending order of strength")
print("Caves also appear, marked by a @")
print("To fight an enemy, or enter a cave, walk over them")
print("You are the number in the center. Your number will reflect your level")
print("In order to move, you must input w, a, s, or d")
print("After you defeat an enemy, you will gain a level. If you lose you lose a level")
print("Your goal is to reach level 9")
print("Once you are level 9, you must answer a riddle with an integer")
print("Godspeed, traveler")
# Tutorial for the game

gamestart = input('Enter anything to start: ')
# Starts up the game
character = 1
# Characters level
map = []
# Map list that contains every tile
charposition = [0,0]
# Horizontal and vertical coordinates of the character in the full world map
dictmap = {
str(charposition): str(map)
}
# This dictionary holds the full world map

def updatemap(): # This function updates the dictionary that holds all of the map
    global dictmap
    global map
    dictmap[tuple(charposition)] = map.copy()

tile = ""
def tilegen(insert_append, index):
# Inserts or appends tiles at a certain index
    global tile
    tile = random.randint(1, 501)
# Generates a random number which will be used to determine which tile is generated
    if insert_append == 1: # Appending
        if tile <= 300:
            map.append("-")
        elif tile <= 380:
            map.append("=")
        elif tile <= 440:
            map.append("/")
        elif tile <= 475:
            map.append("_")
        elif tile <= 490:
            map.append("~")
# Enemies:
        elif tile <= 495:
            map.append("!")
        elif tile <= 499:
            map.append("&")
        elif tile <= 500:
            map.append("$")
# Cave:
        elif tile <= 501:
            map.append("@")
    if insert_append == 0:
# Inserts at the index
        if tile <= 300:
            map.insert(index, "-")
        elif tile <= 380:
            map.insert(index, "=")
        elif tile <= 440:
            map.insert(index, "/")
        elif tile <= 475:
            map.insert(index, "_")
        elif tile <= 490:
            map.insert(index, "~")
        elif tile <= 495:
            map.insert(index, "!")
        elif tile <= 499:
            map.insert(index, "&")
        elif tile <= 500:
            map.insert(index, "$")
        elif tile <= 501:
            map.insert(index, "@")
def mapgen():
    global rendermap
# The map with the character
    global map
    map = []
    for i in range(261):
        tilegen(1,0)
# Generates whole map
    updatemap()
# Updates dictionary
    rendermap = map.copy()
# Sets render map to a copy of the map
mapgen()
def movement(direction):
    global rendermap
    global map  
    if direction == "w":
        charposition[1] -= 1
# Edits character's position based on direction
        if tuple(charposition) in dictmap:
            map[:] = dictmap[tuple(charposition)]
        else:
            for i in range(29):
                tilegen(0, i) 
                map.pop((8 * 29) + i) 
# Adds 29 tiles while removing the bottom 29
        updatemap()
# Updates map each time
    if direction == "s":
# Vice versa
        charposition[1] += 1  
        if tuple(charposition) in dictmap:
            map[:] = dictmap[tuple(charposition)]
        else:
            for i in range(29):
                tilegen(1, 0)  
            del map[:29] 
        updatemap()
    if direction == "d": 
        charposition[0] += 1
        if tuple(charposition) in dictmap:
            map[:] = dictmap[tuple(charposition)]
        else:
            for i in range(9):
                tilegen(0, (i + 1) * 29 - 1)  
            for i in range(8, -1, -1):
                del map[i * 29] 
# Adds 9 tiles to the right most side while removing the left most side
        updatemap()
    if direction == "a":
# Vice versa
        charposition[0] -= 1
        if tuple(charposition) in dictmap:
            map[:] = dictmap[tuple(charposition)]
        else:
            for i in range(9):
                tilegen(0, i * 29)
            for i in range(9):
                del map[(i + 1) * 29 - 1]
        updatemap()
    rendermap = map.copy()
def printmap():
    global rendermap
    mapi = 0
    mapi2 = 0
    mapline = ""
    for i in range(9):
        for mapi2 in range(29):
            mapline = mapline + rendermap[mapi]
            mapi = mapi + 1
        print(mapline)
        mapline = ""
# Prints out the rendered map in order for the user to see
def hitscan(enemy,lvl):
# Checks if user is on top of an enemy/cave
    global character
    if map[131] == enemy:
# If the location of the character is the same as the enemy in the parameters, a fight begins
        if character >= lvl:
            fightchance = lvl/(character+lvl)
# Equation for the chance
            fightchance = round(fightchance*100)
            fightrandom = random.randint(1,100)
# When character is stronger, give the character the higher chance
            if fightrandom >= fightchance:
                print("You have defeated the enemy! Grant +"+ str(lvl) +" points!")
                character += lvl
                print("Current level:" + " " + str(character))
# Win case, you gain the level of the enemy
            else:
                print("You have lost to the enemy! Grant -"+ str(lvl) +" points!")
                if character <= 1:
                    print("Current level: 1")
                    character = 1
                else:
                    character -= lvl
                    print("Current level:" + " " + str(character))
# Loss case, you lose the level of the enemy
        else:
            fightchance = character/(character+lvl)
            fightchance = round(fightchance*100)
            fightrandom = random.randint(1,100)
            if fightrandom <= fightchance:
# When character is weaker, give the character the lower chance
                print("You have defeated the enemy! Grant +"+ str(lvl) +" points!")
                character += lvl
                print("Current level:" + " " + str(character))
            else:
                print("You have lost to the enemy! Grant -"+ str(lvl) +" points!")
                if character <= 1:
                    print("Current level: 1")
                    character = 1
                else:
                    character -= lvl
                    print("Current level:" + " " + str(character))
        map[131] = "."
# When enemy is encountered and done fighting, they turn into a . to signify death
    elif map[131] == "@":
# If you are on top of a cave
        for i in range(1,random.randint(1,3)):
# Amount of times user will search
            loot = random.randint(1,3)
# The loot value the user will find
            if loot == 1:
                print("Searching for loot...")
                print("Found nothing")
            if loot == 2:
                print("Searching for loot...")
                print("Gained 1 level!")
                character += 1
                print("Current level: " + str(character))
            if loot == 3:
                print("Searching for loot...")
                print("Gained 2 level!")
                character += 2
                print("Current level: " + str(character))
        map[131] = "."
# Once cave is done, it becomes a period to signify its completion.
rendermap[131] = str(character)
# Turns the center of the rendered map into the character
printmap()
while True:
    moves = ["w","a","s","d"]
# List of possible movements
    move = ""
    while move not in moves:
        move = input('Which way do you want to move (w,a,s,d)? ').lower()
# When your input for moves is not a valid move, then repeat this
    movement(move)
# Move the way that you inputted
    updatemap()
    rendermap[131] = str(character)
    print ("Loading new line...")
    printmap()
    hitscan("!",1)
    hitscan("&",2)
    hitscan("$",3)
# Hitscan for each enemy
    move = ""
# Resets move
    if character >= 9:
        character == 9
# If you reach the max level of nine, execute the final riddle
        print("Congrat's! You have reached the final level.")
        print("Now you must answer a riddle.")
        riddle = random.randint(1,3)
# Chooses a random riddle
        if riddle == 1:
            answer = input("I am a single-digit number. If you multiply me by myself, then substract me, you get 72. What number am I? ")
            if answer == "9":
                print("Congrats! You've beat the game!")
                break
            else:
                print("Uh oh. Going back to level 1!")
                character = 1
        if riddle == 2:
            answer = input("I am an odd number. If you take away one letter from my name, I become even. What number am I? ")
            if answer == "7":
                print("Congrats! You've beat the game!")
                break
            else:
                print("Uh oh. Going back to level 1!")
                character = 1
        if riddle == 3:
            answer = input("I am the sum of the first two prime numbers. What number am I? ")
            if answer == "5":
                print("Congrats! You've beat the game")
                break
            else:
# If you lose, restart
                print("Uh oh. Going back to level 1!")
                character = 1

