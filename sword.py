def start_adventure():
    print("You stand before a mysterious castle. 🏰")
    print("The gate is open, and you can also see a cave nearby.")
    
    choice1 = input("Do you want to enter the castle or go to the cave? (castle/cave): ").lower()
    
    if choice1 == "castle":
        print("\nInside the castle, you see a shiny sword and a sleeping dragon. 🐉")
        choice2 = input("Do you take the sword or sneak past the dragon? (sword/sneak): ").lower()
        
        if choice2 == "sword":
            print("\nThe dragon wakes up! But you slay it with the sword. You win! 🗡️")
        elif choice2 == "sneak":
            print("\nYou sneak past the dragon and find treasure. You win! 🪙")
        else:
            print("\nYou hesitate too long. The dragon wakes up and you lose. ☠️")
    
    elif choice1 == "cave":
        print("\nThe cave is dark and cold. You hear a growl. 🦇")
        choice2 = input("Do you light a torch or run away? (torch/run): ").lower()
        
        if choice2 == "torch":
            print("\nYou scare the creature away and find a hidden passage. You win! 🔦")
        elif choice2 == "run":
            print("\nYou trip on a rock and faint. Game over. 😵")
        else:
            print("\nLost in the dark, you never return. Game over. 🕳️")
    
    else:
        print("\nYou stand still and do nothing. A ghost takes you. Game over. 👻")

# Start the game
start_adventure()
