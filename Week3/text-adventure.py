# I made some additions to this program. The first is I made this entire program and function. I also made each question branch into 3, leading to 27 different endings of the
# story. Finally, I used a while loop to ask the user at the end of the program if they want to play again, and will repeat the "adventure" until the user enter no.
"""
Brandon Arroyo
09/17/2015
"""



def adventure_game():
  print("""
  You wake up on the floor of a grand yet dusty old mansion. The hallway smells of old wood and adventure. On a table is a flickering CANDLE, on the floor is a rusty KEY, and on the shelf is a large MAP rolled up with a ribbon.""")
  choice1 = input("Which do you pick up: the CANDLE, the KEY, or the MAP? ").lower()

  if choice1 == "candle":
    print("You lift the candle and it illuminates the hallway. The dim flame makes shadows dance on the walls. Ahead, you notice a STARICASE spiraling upward, a DOOR opening to a dark room, and a moth-eaten CURTAIN covering a drafty window.")
    choice2 = input("Do you go up the STAIRCASE, open the DOOR, or peek behind the CURTAIN? ").lower()

    if choice2 == "staircase":
      print("You climb the staircase. At the top are three doors: LEFT, RIGHT, and STRAIGHT.")
      choice3 = input("Which door do you choose: LEFT, RIGHT, or STRAIGHT? ").lower()

      if choice3 == "left":
        print("The room is empty except for dust and cobwebs. The door locks behind you - you're stuck for good.\nGAME OVER")
      elif choice3 == "right":
        print("You discover a hidden library filled with journals explaining the mansion’s history. You use them to find your way out.\nVICTORY!")
      elif choice3 == "straight":
        print("The hallway leads to a boarded window. You can’t break through and must turn back, but the way behind is sealed.\nGAME OVER")
      else:
        print("You choose an invalid action. You took too long to choose and go insane.\nGAME OVER")

    elif choice2 == "door":
      print("In the basement you find a CHEST, a LADDER, and a BARREL.")
      choice3 = input("What do you check: CHEST, LADDER, or BARREL? ").lower()

      if choice3 == "chest":
        print("Inside you find old silverware, beautiful but heavy. When you try to carry it, the chest lid snaps shut.\nGAME OVER.")
      elif choice3 == "ladder":
        print("The ladder leads to a small hatch that opens directly outside into the garden.\nVICTORY!")
      elif choice3 == "barrel":
        print("You peek inside and fall into it. Hours later, someone finds you and lets you out, but the adventure is over.\nGAME OVER")
      else:
        print("You choose an invalid action. You took too long to choose and go insane.\nGAME OVER")

    elif choice2 == "curtain":
      print("Behind it is a WINDOW, a faded PAINTING, and a small LEVER on the wall.")
      choice3 = input("What do you investigate: WINDOW, PAINTING, or LEVER? ").lower()

      if choice3 == "window":
        print("You climb out and land safely on the soft grass. The fresh air fills your lungs.\nVICTORY!")
      elif choice3 == "painting":
        print("You lift it and discover only a blank wall. When you turn back, the curtain blocks the way, trapping you.\nGAME OVER")
      elif choice3 == "lever":
        print("You pull it and a secret door swings open, leading to the driveway outside.\nVICTORY!")
      else:
        print("You choose an invalid action. You took too long to choose and go insane.\nGAME OVER")

    else:
      print("You choose an invalid action. You took too long to choose and go insane.\nGAME OVER")

  elif choice1 == "key":
    print("As the key jingles in your hand, you continue down the hallway. Ahead, you notice a LOCKED DOOR, a trapdoor to the ATTIC, and an slightly upturned plank in the FLOORBOARDS.")
    choice2 = input("Do you try the LOCKED DOOR, climb to the ATTIC, or check the FLOORBOARDS? ").lower()

    if choice2 == "locked door" or choice2 == "locked" or choice2 == "door":
      print("Inside is a study with a DESK, a BOOKCASE, and a large GLOBE.")
      choice3 = input("What do you inspect: DESK, BOOKCASE, or GLOBE? ").lower()

      if choice3 == "desk":
        print("In the drawer is a bundle of letters from the mansion’s former owner. They give you the combination to the front gate.\nVICTORY!")
      elif choice3 == "bookcase":
        print("You tug on a shelf, but the whole case tips over, trapping you under its weight.\nGAME OVER")
      elif choice3 == "globe":
        print("You spin it, and it clicks open, revealing a tiny key inside. It unlocks a side door to freedom.\nVICTORY!")
      else:
        print("You choose an invalid action. You took too long to choose and go insane.\nGAME OVER")

    elif choice2 == "attic":
      print("Dusty trunks surround you. There’s a CHEST, a WINDOW, and a TRUNK covered in stickers.")
      choice3 = input("Do you open the CHEST, look through the WINDOW, or check the TRUNK? ").lower()

      if choice3 == "chest":
        print("Inside are dusty costumes and masks. You try one on and accidentally lock the trunk with yourself inside.\nGAME OVER")
      elif choice3 == "window":
        print("You push it open and climb onto the roof, then down to the garden.\nVICTORY!")
      elif choice3 == "trunk":
        print("It’s full of postcards from around the world. They distract you for hours until night falls, and you never find a way out.\nGAME OVER")
      else:
        print("You choose an invalid action. You took too long to choose and go insane.\nGAME OVER")

    elif choice2 == "floorboards":
      print("You lift them to reveal a TOY BOX, a small TUNNEL, and a shiny COIN.")
      choice3 = input("What do you pick: TOY BOX, TUNNEL, or COIN? ").lower()

      if choice3 == "toy box":
        print("You discover old toys that belonged to the children of the house. Among them is a second map showing a clear exit path.\nVICTORY!")
      elif choice3 == "tunnel":
        print("You crawl inside, but the tunnel is too tight, and you can’t turn around.\nGAME OVER")
      elif choice3 == "coin":
        print("It’s valuable, but while admiring it, you don’t notice the floor resealing itself above you.\nGAME OVER")
      else:
        print("You choose an invalid action. You took too long to choose and go insane.\nGAME OVER")

    else:
      print("You choose an invalid action. You took too long to choose and go insane.\nGAME OVER")

  elif choice1 == "map":
    print("You unroll the map to inspect it. The map shows parts of the mansion marked with big red X's. According to the map, you walk down the hallway and see a HALLWAY leading to the basement, an exit to the BACKYARD, and a loose RUG on the floor. ")
    choice2 = input("Do you follow the HALLWAY, go to the BACKYARD, or lift the RUG? ").lower()

    if choice2 == "hallway":
      print("At the end you see a BALCONY, a BEDROOM, and a HALLWAY with portraits.")
      choice3 = input("Where do you go: BALCONY, BEDROOM, or HALLWAY? ").lower()

      if choice3 == "balcony":
        print("From here you spot a ladder resting against the house. You climb down and escape.\nVICTORY!")
      elif choice3 == "bedroom":
        print("The bed looks inviting, and you decide to rest. When you wake, the door won’t open anymore.\nGAME OVER")
      elif choice3 == "hallway":
        print("The portraits’ eyes seem to follow you. At the end is a small service door that opens to the outside.\nVICTORY!")
      else:
        print("You choose an invalid action. You took too long to choose and go insane.\nGAME OVER")

    elif choice2 == "backyard":
      print("Outside you see a sunny garden with a FOUNTAIN, a BENCH, and a SHED.")
      choice3 = input("Where do you explore: FOUNTAIN, BENCH, or SHED? ").lower()

      if choice3 == "fountain":
        print("You sip the water, refreshing yourself before leaving through the garden gate.\nVICTORY!")
      elif choice3 == "bench":
        print("You sit to rest. Hours pass, the sun sets, and the gate locks for the night.\nGAME OVER")
      elif choice3 == "shed":
        print("Inside are rusty tools. The door jams, and you’re stuck inside.\nGAME OVER")
      else:
        print("You choose an invalid action. You took too long to choose and go insane.\nGAME OVER")

    elif choice2 == "rug":
      print("Underneath you discover a TRAPDOOR, a NOTE, and a small BOX.")
      choice3 = input("What do you open: TRAPDOOR, NOTE, or BOX? ").lower()

      if choice3 == "trapdoor":
        print("You descend into a tunnel that leads safely outside the mansion.\nVICTORY!")
      elif choice3 == "note":
        print("The note warns “Do not stay too long.” But while reading, the rug falls back into place and hides you forever.\nGAME OVER")
      elif choice3 == "box":
        print("Inside is a set of keys. One fits perfectly in the front door, and you step outside free at last.\nVICTORY!")
      else:
        print("You choose an invalid action. You took too long to choose and go insane.\nGAME OVER")

    else:
      print("You choose an invalid action. You took too long to choose and go insane.\nGAME OVER")

  else:
    print("You choose an invalid action. You took too long to choose and go insane.\nGAME OVER")


def try_again():
  adventure_game()
  play_again = input("\nPlay Again(y/n)? ").lower()
  while play_again == "y":
    adventure_game()
    play_again = input("\nPlay Again(y/n)? ").lower()
  print("\nThanks for playing!")

try_again()


