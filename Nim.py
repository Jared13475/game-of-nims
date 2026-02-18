import random
import turtle as trtl
from tkinter import messagebox

#------------------Setup------------------#

#Window setup
wn = trtl.Screen()

#Rock object added
wn.addshape("rock.gif")
rock = trtl.Turtle()
rock.shape("rock.gif")
rock.speed(0)
rock.penup()
rock.hideturtle()
rock.teleport(-420, 360)

#Writer Turtle
writer = trtl.Turtle()
writer.hideturtle()
writer.penup()
writer.teleport(0, 100)
writer.write(f"WELCOME TO THE GAME OF NIMS!\nPress the red for PVP\nPress the green for PVC\nPress the blue for PVSC", align = "center", font = ("Times New Roman", 20, "normal"))

#Player 1
p1_turn = True

#Player 2
p2_turn = False

num_list = []
for i in range(10,31): #Makes list of all allowed inputs for rock amount
        num_list.append(str(i))

#------------------Function Definitions------------------#

#Function that shows menu
def menu():
    global rocks
    global play
    print("\nWELCOME TO THE GAME OF NIMS!\n")
    print("Press 1 for PVP\nPress 2 for PVC\nPress 3 for PVSC\n")
    play = int(input("What gamemode do you want to play: ")) #asks for what gamemode
    rocks = int(input("How many rocks do you want to play with? (10-30): ")) #asks for amount of rocks to play with

#Function that stamps the rows of rocks
def place_rocks(amount):
    rock.teleport(-420, 360) #teleports it back to starting position to place rocks on first row
    for i in range(amount): #taking input from rocks
        if rock.xcor() >= 470: #places rocks on row below
            rock.penup()
            rock.teleport(-420, rock.ycor() - 60)
            rock.pendown()
            rock.stamp()
            rock.penup()
            rock.forward(90)
            rock.pendown()
        else: #places rocks on first row
            rock.stamp()
            rock.penup()
            rock.forward(90)
            rock.pendown()

#Onclick for PVP
def pvp_enable(x, y):
    global play
    global rocks
    writer.clear()
    PVP.hideturtle()
    PVC.hideturtle()
    PVSC.hideturtle()
    play = 1
    rocks = wn.textinput(str("Rock amount"), "How many rocks do you want to play with? (10-30): ")
    while rocks not in num_list:
        messagebox.showinfo("INPUT", "Invalid Input")
        rocks = wn.textinput(str("Rock amount"), "How many rocks do you want to play with? (10-30): ")
    rocks = int(rocks)
    place_rocks(int(rocks))
    start_digi()

#Onclick for PVC
def pvc_enable(x, y):
    global play
    global rocks
    writer.clear()
    PVP.hideturtle()
    PVC.hideturtle()
    PVSC.hideturtle()
    play = 2
    rocks = wn.textinput(str("Rock amount"), "How many rocks do you want to play with? (10-30): ")
    while rocks not in num_list:
        messagebox.showinfo("INPUT", "Invalid Input")
        rocks = wn.textinput(str("Rock amount"), "How many rocks do you want to play with? (10-30): ")
    rocks = int(rocks)
    place_rocks(int(rocks))
    start_digi()

#Onclick for PVSC
def pvsc_enable(x, y):
    global play
    global rocks
    writer.clear()
    PVP.hideturtle()
    PVC.hideturtle()
    PVSC.hideturtle()
    play = 3
    rocks = wn.textinput(str("Rock amount"), "How many rocks do you want to play with? (10-30): ")
    while rocks not in num_list:
        messagebox.showinfo("INPUT", "Invalid Input")
        rocks = wn.textinput(str("Rock amount"), "How many rocks do you want to play with? (10-30): ")
    rocks = int(rocks)
    place_rocks(int(rocks))
    start_digi()

#Function that deals with turns in PVP
def take_turn():
    global rocks
    global player
    if player == 1: #checks for who goes first
        p1_turn = True
    elif player == 2:
        p1_turn = False
    print(f"\nPlayer {player} turn")
    if p1_turn == True:
        play = int(input("\nHow many would you like to take from the pile? (1-3): ")) #asks how many rocks user would like to take
        while play > 3: #checks for a valid input
            print("\nInvalid Input")
            play = int(input("\nHow many would you like to take from the pile? (1-3): "))
        print(f"\nPlayer {player} took {play} rocks.\n")
        rocks = rocks - int(play) #gives the new amount of rocks left
        if rocks <= 0: #checks for if there are less than 0 rocks
            rocks = 0
        print(f"There are {rocks} rocks left in the pile")
        p1_turn = False #sets the turn to false so the other user can take turn
    elif p1_turn == False:
        play = int(input("\nHow many would you like to take from the pile? (1-3): ")) #asks for how many rocks user would like to take
        while play > 3: #checks for valid input
            print("\nInvalid Input")
            play = int(input("\nHow many would you like to take from the pile? (1-3): "))
        print(f"\nPlayer {player} took {play} rocks.\n")
        rocks = rocks - int(play) #gives the new amount of rocks left
        if rocks <= 0: #checks for if there are less than 0 rocks
            rocks = 0
        print(f"There are {rocks} rocks left in the pile")
        p1_turn = True #sets the turn to true so that it goes back to player 1's turn

#Function that takes random amount of rocks
def computer_turn():
    global rocks
    if player == 1: #checks for who goes first
        p1_turn = True
    elif player == 2:
        p1_turn = False
    print(f"\nPlayer {player} turn")
    if p1_turn == True:
        play = int(input("\nHow many would you like to take from the pile? (1-3): ")) #asks for how many rocks user would like to take
        while play > 3: #checks for valid input
            print("\nInvalid Input")
            play = int(input("\nHow many would you like to take from the pile? (1-3): "))
        print(f"\nPlayer {player} took {play} rocks.\n")
        rocks = rocks - int(play) #gives the new amount of rocks left
        if rocks <= 0: #checks for if there are less than 0 rocks
            rocks = 0
        print(f"There are {rocks} rocks left in the pile")
        p1_turn = False #sets the turn to false so the other user can take turn
    elif p1_turn == False:
        play = random.randint(1,3) #computer takes a random amount of rocks
        print(f"\nPlayer {player} took {play} rocks.\n")
        rocks = rocks - int(play) #gives the new amount of rocks left
        if rocks <= 0: #checks for if there are less than 0 rocks
            rocks = 0
        print(f"There are {rocks} rocks left in the pile")
        p1_turn = True #sets the turn to true so that player 1 can take turn

#Function that takes a calculated amount of rocks
def smart_computer_turn():
    global rocks
    if player == 1: #checks for who goes first
        p1_turn = True
    elif player == 2:
        p1_turn = False
    print(f"\nPlayer {player} turn")
    if p1_turn == True:
        play = int(input("\nHow many would you like to take from the pile? (1-3): ")) #asks for how many user would like to take
        while play > 3: #checks for valid play
            print("\nInvalid Input")
            play = int(input("\nHow many would you like to take from the pile? (1-3): "))
        print(f"\nPlayer {player} took {play} rocks.\n")
        rocks = rocks - int(play) #gives the new amount of rocks left
        if rocks <= 0: #checks for if there are less than 0 rocks
            rocks = 0
        print(f"There are {rocks} rocks left in the pile")
        p1_turn = False #sets turn to false so that smart computer can take turn
    elif p1_turn == False:
        if rocks % 4 == 2: #smart computer calculations for how many rocks to take
            play = 1
        elif rocks % 4 == 3:
            play = 2
        elif rocks % 4 == 0:
            play = 3
        elif rocks % 4 == 1:
            play = random.randint(1,3)
        print(f"\nPlayer {player} took {play} rocks.\n")
        rocks = rocks - int(play) #gives the new amount of rocks left
        if rocks <= 0: #checks for is there are less than 0 rocks
            rocks = 0
        print(f"There are {rocks} rocks left in the pile")
        p1_turn = True #sets turn to True so player 1 can take turn

#Function that checks invalid play
def invalid(play):
    while not(int(play.isdigit())): #checks for all types of invalid inputs
        messagebox.showinfo("INPUT", "Invalid Input")
        return False
    while int(play) > 3:
        messagebox.showinfo("INPUT", "Invalid Input")
        return False
    while int(play) < 1:
        messagebox.showinfo("INPUT", "Invalid Input")
        return False
    
    return True

#Function that does PVP on screen
def digi_PVP():
    global rocks
    global player
    if player == 1: #checks for who goes first
        p1_turn = True
    elif player == 2:
        p1_turn = False
    writer.penup()
    writer.teleport(0, 100)
    writer.write(f"\nPlayer {player} turn", align = "center", font = ("Times New Roman", 20, "normal"))
    if p1_turn == True:
        play = wn.textinput("Play", "How many would you like to take from the pile? (1-3): ") #asks for how many rocks the user would like to take on screen
        while not invalid(play):
            play = wn.textinput("Play", "How many would you like to take from the pile? (1-3): ")
        writer.clear()
        messagebox.showinfo("TAKEN", f"Player {player} took {play} rocks.")
        rocks = rocks - int(play) #gives the new amount of rocks left
        if rocks <= 0: #checks for if there are less than 0 rocks
            rocks = 0
        rock.clear()
        place_rocks(rocks) #places the rocks on screen
        writer.penup()
        writer.teleport(0, -150)
        writer.write(f"There are {rocks} rocks left in the pile", align = "center", font = ("Times New Roman", 20, "normal"))
        p1_turn = False #sets turn to false so the other player can take turn
    elif p1_turn == False:
        play = wn.textinput("Play", "How many would you like to take from the pile? (1-3): ") #asks for how many rocks the user would like to take on screen
        while not invalid(play):
            play = wn.textinput("Play", "How many would you like to take from the pile? (1-3): ")
        writer.clear()
        messagebox.showinfo("TAKEN", f"Player {player} took {play} rocks.")
        rocks = rocks - int(play) #gives the new amount of rocks
        if rocks <= 0: #checks for if there are less than 0 rocks
            rocks = 0
        rock.clear()
        place_rocks(rocks) #places the rocks on screen
        writer.penup()
        writer.teleport(0, -150)
        writer.write(f"There are {rocks} rocks left in the pile", align = "center", font = ("Times New Roman", 20, "normal"))
        p1_turn = True #sets to true so player 1 can take turn

#Function that does PVC on screen
def digi_PVC():
    global rocks
    global player
    if player == 1: #checks for who goes first
        p1_turn = True
    elif player == 2:
        p1_turn = False
    writer.penup()
    writer.teleport(0, 100)
    writer.write(f"\nPlayer {player} turn", align = "center", font = ("Times New Roman", 20, "normal"))
    if p1_turn == True:
        play = wn.textinput("Play", "How many would you like to take from the pile? (1-3): ") #asks for how many rocks the user would like to take on screen
        while not invalid(play):
            play = wn.textinput("Play", "How many would you like to take from the pile? (1-3): ")
        writer.clear()
        messagebox.showinfo("TAKEN", f"Player {player} took {play} rocks.")
        rocks = rocks - int(play) #gives the new amount of rocks left
        if rocks <= 0: #checks for if there are less than 0 rocks
            rocks = 0
        rock.clear()
        place_rocks(rocks) #places the rocks on screen
        writer.penup()
        writer.teleport(0, -150)
        writer.write(f"There are {rocks} rocks left in the pile", align = "center", font = ("Times New Roman", 20, "normal"))
        p1_turn = False #sets turn to false so computer can take turn
    elif p1_turn == False:
        play = random.randint(1,3) #computer takes a random amount of rocks (1-3)
        messagebox.showinfo("TAKEN", f"Player {player} took {play} rocks.")
        writer.clear()
        rocks = rocks - int(play) #gives the new amount of rocks left
        if rocks <= 0: #checks for if there are less than 0 rocks
            rocks = 0
        rock.clear()
        place_rocks(rocks) #places the rocks on screen
        writer.penup()
        writer.teleport(0, -150)
        writer.write(f"There are {rocks} rocks left in the pile", align = "center", font = ("Times New Roman", 20, "normal"))
        p1_turn = True #sets to true so that player can take turn

#Function that does PVSC on screen
def digi_PVSC():
    global rocks
    global player
    if player == 1: #checks for who goes first
        p1_turn = True
    elif player == 2:
        p1_turn = False
    writer.penup()
    writer.teleport(0, 100)
    writer.write(f"\nPlayer {player} turn", align = "center", font = ("Times New Roman", 20, "normal"))
    if p1_turn == True:
        play = wn.textinput("Play", "How many would you like to take from the pile? (1-3): ") #asks for how many rocks the user would like to take on screen
        while not invalid(play):
            play = wn.textinput("Play", "How many would you like to take from the pile? (1-3): ")
        writer.clear()
        messagebox.showinfo("TAKEN", f"Player {player} took {play} rocks.")
        rocks = rocks - int(play) #gives the new amount of rocks left
        if rocks <= 0: #checks for if there are less than 0 rocks
            rocks = 0
        rock.clear()
        place_rocks(rocks) #places the rocks on screen
        writer.penup()
        writer.teleport(0, -150)
        writer.write(f"There are {rocks} rocks left in the pile", align = "center", font = ("Times New Roman", 20, "normal"))
        p1_turn = False #sets to False so that smart computer can take turn
    elif p1_turn == False:
        if rocks % 4 == 2: #smart computer calculations for how many rocks to take
            play = 1
        elif rocks % 4 == 3:
            play = 2
        elif rocks % 4 == 0:
            play = 3
        elif rocks % 4 == 1:
            play = random.randint(1,3)
        messagebox.showinfo("TAKEN", f"Player {player} took {play} rocks.")
        writer.clear()
        rocks = rocks - int(play) #gives the new amount of rocks left
        if rocks <= 0: #checks for if there are less than 0 rocks
            rocks = 0
        rock.clear()
        place_rocks(rocks) #places the rocks on screen
        writer.penup()
        writer.teleport(0, -150)
        writer.write(f"There are {rocks} rocks left in the pile", align = "center", font = ("Times New Roman", 20, "normal"))
        p1_turn = True #sets to true so that player 1 can take turn

#Function that checks for amount of rocks left
def none_left():
    global win
    global player
    if rocks <= 0: #checks for if there are less than or equal to 0 rocks left
        if player == 1: #prints the loser depending on who took the last turn
            print(f"\nPlayer {player} loses!\n")
            win = True
        elif player == 2:
            print(f"\nPlayer {player} loses!\n")
        win = True
        return True
    else:
        if player == 1: #sets the player to other player after turn is taken
            player = 2
        elif player == 2:
            player = 1
        return False

#Function that checks for amount of rocks left and displays loser
def digi_none_left():
    global win
    global player
    if rocks <= 0: #checks for if there are less than or equal to 0 rocks 
        if player == 1: #prints the loser depending on who took last turn
            writer.penup()
            writer.teleport(0, 100)
            writer.write(f"Player {player} loses!", align = "center", font = ("Times New Roman", 20, "normal"))
            win = True
        elif player == 2:
            writer.penup()
            writer.teleport(0, 100)
            writer.write(f"Player {player} loses!", align = "center", font = ("Times New Roman", 20, "normal"))
        win = True
        return True
    else:
        if player == 1: #sets the player to other player after turn is taken
            player = 2
        elif player == 2:
            player = 1
        return False

#Function to restart game
def restart():
    global replay
    global player
    if replay == "y": #checks for if the user wants to play again
        start()
    elif replay == "n":
        print("Thank you for playing\n")

#Function to restart game on screen
def digi_restart():
    global replay
    global player
    writer.clear()
    if replay == "y": #checks for if user wants to play again
        writer.penup() #prints the start menu
        writer.teleport(0, 100)
        writer.write(f"WELCOME TO THE GAME OF NIMS!\nPress the red for PVP\nPress the green for PVC\nPress the blue for PVSC", align = "center", font = ("Times New Roman", 20, "normal"))
        PVP.showturtle()
        PVP.onclick(pvp_enable)
        PVC.showturtle()
        PVC.onclick(pvc_enable)
        PVSC.showturtle()
        PVSC.onclick(pvsc_enable)
    elif replay == "n":
        writer.clear()
        writer.penup()
        writer.teleport(0, 0)
        writer.write("Thank you for playing!", align = "center", font = ("Times New Roman", 40, "normal"))
    else:
        messagebox.showinfo("INPUT", "Invalid Input")
        replay = wn.textinput(str("REPLAY"), "Do you want to play again? (y/n): ") #asks for if users wants to play again on screen
        digi_restart()


#Function that runs game
def start():
    global win
    global play
    global replay
    global player
    win = False
    menu() #shows menu to ask for which gamemode
    if play == 1: #runs gamemode depending on input
        player = random.randint(1,2) #randomizes who goes first
        while win == False: #while no one wins, users take turns and check for winner
            take_turn()
            if none_left() == True:
                break
            take_turn()
            if none_left() == True:
                break
    elif play == 2: #runs gamemode depending on input
        player = random.randint(1,2) #randomizes who goes first
        while win == False: #while no one wins, users take turns and check for winner
            computer_turn()
            if none_left() == True:
                break
            computer_turn()
            if none_left() == True:
                break
    elif play == 3: #runs gamemode depending on input
        player = random.randint(1,2) #randomizes who goes first
        while win == False: #while no one wins, users take turns and check for winner
            smart_computer_turn()
            if none_left() == True:
                break
            smart_computer_turn()
            if none_left() == True:
                break
    else:
        print("\nInvalid Input\n") #if the input doesn't match the gamemodes, runs start menu again
        menu()
    replay = input("Do you want to play again? (y/n): ") #asks for if users wants to play again
    restart()

#Function that runs game digitally
def start_digi():
    global win
    global play
    global replay
    global player
    win = False
    writer.penup()
    writer.teleport(0, -150)
    writer.write(f"There are {rocks} rocks left in the pile", align = "center", font = ("Times New Roman", 20, "normal")) #states how many rocks are left in beginning
    if play == 1: #sets gamemode depending on which button pressed
        player = random.randint(1,2) #randomizes who goes first
        while win == False:#while there is no winner, users take turn and check for winner
            digi_PVP()
            if digi_none_left() == True:
                break
            digi_PVP()
            if digi_none_left() == True:
                break
    elif play == 2: #sets gamemode depending on which button pressed
        player = random.randint(1,2) #randomizes who goes first
        while win == False: #while there is no winner, users take turn and check for winner
            digi_PVC()
            if digi_none_left() == True:
                break
            digi_PVC()
            if digi_none_left() == True:
                break
    elif play == 3: #sets gamemode depending on which button pressed
        player = random.randint(1,2) #randomizes who goes first
        while win == False:#while there is no winner, users take turn and check for winner
            digi_PVSC()
            if digi_none_left() == True:
                break
            digi_PVSC()
            if digi_none_left() == True:
                break
    else:
        menu()
    replay = wn.textinput(str("REPLAY"), "Do you want to play again? (y/n): ") #asks for if users wants to play again on screen
    digi_restart()

#------------------Main Code------------------#

#PVP Turtle
PVP = trtl.Turtle(shape = "circle") #button that sets gamemode to PVP
PVP.penup()
PVP.shapesize(5)
PVP.color("red")
PVP.teleport(-200, -100)
PVP.onclick(pvp_enable)

#PVC Turtle
PVC = trtl.Turtle(shape = "circle") #button that sets gamemode to PVC
PVC.penup()
PVC.shapesize(5)
PVC.color("green")
PVC.teleport(0, -100)
PVC.onclick(pvc_enable)

#PVSC Turtle
PVSC = trtl.Turtle(shape = "circle") #button that sets gamemode to PVSC
PVSC.penup()
PVSC.shapesize(5)
PVSC.color("blue")
PVSC.teleport(200, -100)
PVSC.onclick(pvsc_enable)

start() #starts game in terminal

wn.mainloop()