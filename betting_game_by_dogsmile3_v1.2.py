import random
import datetime
import os
import sys
import time
count = 0
color = random.choice(["red", "black"])
print("welcome to the game, this game version 1.2")
time.sleep(1.5)
print("enter your name: ")
name = input()
time.sleep(1)
print("welcome", name)

def earn():

    global points
    points = 0
    print(f"your points are {points}")
    print('enter "mine" to get more points \nor enter "done" to start betting game ')
    added_points = 0
    count = 0
    add = input()

    while True:
        if add.lower() ==  "mine" :
            print("plus 1 point")
            added_points += 1
            print(f"your total earned points by now is {added_points}")

        elif add.lower() == "done":
            print(f"you earned {added_points} points \n now you are going to play betting game")
            points += added_points
            break
        else:
            print("please enter a valid input")
            print(f"your points are {added_points}")
            print('enter "mine" to get more points \n or enter "done" to start betting game ')
        start = datetime.datetime.now()
        add = input()
        end = datetime.datetime.now()
        if (end - start).seconds < 10:
            print("too fast")
            count += 1
            if count > 10:
                print("you are cheating, download the game again")
                time.sleep(1)
                print("3%")
                time.sleep(0.50)
                print("44%")
                time.sleep(0.50)
                print("89%")
                time.sleep(0.50)
                print("99%")
                time.sleep(0.50)
                print("100%")
                print("bye")
                time.sleep(0.50)
                os.remove(os.path.realpath(sys.argv[0]))

    game()
def game():
    global points
    global color
    while True:
        if points <= 0:
            print("you lose")
            break
        print("enter color red or black: ")
        color_choice = input()
        if color_choice.lower() == "red" or color_choice.lower() == "black":
            pass
        else:
           print("choose color again")
           continue



        color = random.choice(["red", "black"])
        print("enter how many points you want to bet: ")
        bet = input()
        while not bet.isnumeric():
            bet = input("enter how many points you want to bet: ")
        bet = int(bet)

        while bet > points:
            print("you dont have such amount of points, choose again")
            bet = input()
            while not bet.isnumeric():
                bet = input("enter how many points you want to bet: ")
            bet = int(bet)
            continue

        if color_choice == "red" and color == "red":
            print(f"you got {bet} points" )
            points += bet
        elif color_choice == "black" and color == "red":
            print(f"you lost {bet} points")
            points -= bet


        if  color_choice == "black" and color == "black":
            print(f"you got {bet} points")
            points += bet
        elif color_choice == "red" and color == "black":
            print(f"you lost {bet} points" )
            points -= bet

        print("the color is", color)
        print("your points is", points)
    earn()
earn()