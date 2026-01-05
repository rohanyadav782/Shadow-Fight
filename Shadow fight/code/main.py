import time
from turtle import Screen,Turtle
from gui import Gui
from attack import Attack

screen=Screen()
screen.title("SHADOW FIGHT")
screen.bgpic("../images/bgpic.gif")
screen.tracer(0)
screen.setup(850,650)

Gui().setup()
Turtle().penup()
Turtle().color("white")
Turtle().hideturtle()

dialogue=Turtle()
dialogue.hideturtle()
FONT=("Comic Sans MS",20,"bold")
attack=Attack()
attack.marking()

screen.tracer(1)
screen.listen()
screen.onkey(attack.player1_turn, "a")
screen.onkey(attack.computer_turn, "k")
screen.onkey(attack.reset_games, "r")

winner=[]
condition=True
while condition:
    screen.update()
    if attack.computer_health<1 or attack.player1_health<1:
        condition=False
        if attack.computer_health<1:
            winner.append("../images/win.gif")
        else:
            winner.append("../images/win2.gif")

time.sleep(1)
screen.clear()
screen.bgpic(winner[0])
winner_pen=Turtle()
winner_pen.hideturtle()
time.sleep(1)
attack.plotting_graph()
attack.create_csv()
