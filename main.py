
def controls():
    print('''
Escape the Tower
________________

Inputs:
    go [direction] -> 'go north'
    get [item] -> 'get sword'
    help -> show controls
    room -> show current room
''')

def currentStatus():
    print(f"Current Room: {currentRoom}")
    print(f"Held Items: {held_items}")
    
    if "item" in rooms[currentRoom] and rooms[currentRoom]["item"]:
        room_item = rooms[currentRoom]["item"]
        print(f"You see a {room_item}.")


held_items = []

currentRoom = "Jail Cell"

#List to hold room information and interactables inside the room.
rooms = {
            "Jail Cell" :{
                            #Hold info on items available in rooms and directions
                            "north": "Hallway",
                            
                         },
            "Hallway"   :{
                            "south": "Jail Cell",
                            "east": "Guardroom",
                            "west": "Statue Room"
                         },
            "Guardroom"   :{
                            "west": "Hallway",
                            "east": "Barracks"
                         },
            "Barracks"   :{
                            "west": "Guardroom",
                            "item": "shield"
                         },
            "Statue Room"   :{
                            "east": "Hallway",
                            "trap": "Statue",
                            "south": "Armory",
                            "north": "Chapel"
                         },
            "Chapel"        :{
            
                            "south": "Statue Room",
                            "east": "Gate",
                            "trap": "Necromancer"
                            },
            "Armory"        :{
            
                            "north": "Statue Room",
                            "item": "sword"
                            },
            "Gate"        :{
            
                            "west": "Chapel",
                            "item": "teleportation scroll"
                            }


        }
        

controls()

while True:
    
    currentStatus()
    
    move = input(">")
    
    #Split the inputs of the user between whitespace and make sure all inputs are lowercase
    move = move.lower()
    move = move.split(" ", 1)
    
    #Handle moving between rooms
    if move[0] == "go":
        #Check if input is valid according to rooms list
        if move[1] in rooms[currentRoom]:
            currentRoom = rooms[currentRoom][move[1]]
            print(f"You have entered the {currentRoom}.")
        else:
            #Handle the player moving an invalid direction
            print(f"You can't move {move[1]}.")
    
    
    if move[0] == "get":
        if move[1] == rooms[currentRoom]["item"]:
            print(f"You picked up the {move[1]}!")
            #Append item to held_items list
            held_items.append(move[1])
            rooms[currentRoom]["item"] = ""
            print(held_items)
        #If there isn't a valid item print to the player
        else:
            print(f"There isn't a {move[1]} in this place.")
    
    if move[0] == "help":
        controls()
    
    #Check if player has the shield and let them through and remove the trap from the dictionary if they do.
    
    if currentRoom == "Statue Room" and "trap" in rooms[currentRoom] and rooms[currentRoom]["trap"]:
        if "shield" in held_items and currentRoom == "Statue Room":
            print("Your shield deflects the blast back into the statue destroying it!")
            rooms[currentRoom]["trap"] = ""
        #If the player doesn't have the shield they lose.
        else:
            print("You are blasted by a laser from a statue and are disintegrated! You are dead.")
            break
    if currentRoom == "Chapel" and "trap" in rooms[currentRoom] and rooms[currentRoom]["trap"]:
        if "sword" in held_items and currentRoom == "Chapel":
            print("You rush the necromancer who imprisoned you here and slice its head clean off!")
            rooms[currentRoom]["trap"] = ""
        #If the player doesn't have the sword they lose.
        else:
            print("You feel your skin begin to melt as the necromancer chants a spell as you turn into a puddle of goo! You are dead.")
            break
    
    #Check if the player picks up the scroll and is in the last room to escape.
    if "teleportation scroll" in held_items and currentRoom == "Gate":
        print("You use the teleportation scroll with the gate and escape the dungeon!")
        break
    
