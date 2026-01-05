import time
from turtle import Turtle,Screen
import random
import matplotlib.pyplot as plot
import  numpy as np
import pandas

class Attack:
    def __init__(self):
        self.colors = ["red","green","blue","orange","purple","brown","black","navy"]
        self.health = Turtle()
        self.health2 = Turtle()
        self.gun1 = Turtle()
        self.gun2 = Turtle()
        self.player1_health = 100
        self.computer_health = 100
        self.player1_damage = []
        self.player2_damage = []
        self.rounds=[]

    def marking(self):
        self.health.penup()
        self.health2.penup()
        self.health.hideturtle()
        self.health2.hideturtle()
        self.health.color("brown")
        self.health2.color("magenta")
        self.health.setpos(-360,-270)
        self.health2.setpos(280,-270)
        self.health.write(self.computer_health,font=("Arial",40,"bold"))
        self.health2.write(self.computer_health,font=("Arial",40,"bold"))
        self.gun1.shape("circle")
        self.gun2.shape("circle")
        self.gun1.color("black")
        self.gun2.color("black")
        self.gun1.penup()
        self.gun2.penup()
        self.gun1.shapesize(1)
        self.gun2.shapesize(1)
        self.gun1.setpos(-300, 10)
        self.gun2.setpos(310, 30)
        self.n1 = Screen().textinput("player name", "Enter player 1 name : ").title()
        self.n2 = Screen().textinput("player name", "Enter player 2 name : ").title()

    def damage(self):
        self.fire = random.randint(5,30)
        return self.fire

    def player1_turn(self):
        self.health2.clear()
        damage=self.damage()
        self.computer_health-=damage
        self.gun1.speed(4)
        self.gun1.forward(600)
        self.gun1.hideturtle()
        self.gun1.setpos(-300, 10)
        self.gun1.showturtle()
        self.player1_damage.append(damage)
        if self.computer_health<1:
            self.health2.write(0, font=("Arial", 40, "bold"))
        else:
            self.health2.write(self.computer_health,font=("Arial",40,"bold"))

    def computer_turn(self):
        self.health.clear()
        damage=self.damage()
        self.gun2.speed(4)
        self.player1_health-=damage
        self.gun2.setheading(180)
        self.gun2.forward(600)
        self.gun2.hideturtle()
        self.gun2.setpos(310,30)
        self.gun2.showturtle()
        self.player2_damage.append(damage)
        if self.player1_health<1:
            self.health.write(0, font=("Arial", 40, "bold"))
        else:
             self.health.write(self.player1_health,font=("Arial",40,"bold"))


    def reset_games(self):
        self.player1_health=100
        self.computer_health=100
        self.health.clear()
        self.health2.clear()
        self.health.write(self.player1_health,font=("Arial",40,"bold"))
        self.health2.write(self.computer_health,font=("Arial",40,"bold"))
        self.player1_damage.clear()
        self.player2_damage.clear()

    def create_csv(self):
        data_dict = {"Rounds":self.rounds,
                     "rohan":self.p1_damage,
                     "sumeet":self.p2_damage }
        data = pandas.DataFrame(data_dict)
        title = self.n1+" vs "+self.n2
        data.to_excel(f"{title}.xlsx",index=False)

    def plotting_graph(self):
        self.p1_damage = self.player1_damage
        self.p2_damage = self.player2_damage
        width=0.3

        if len(self.p2_damage)>len(self.p1_damage):
            diff=len(self.p2_damage)-len(self.p1_damage)
            for x in range(diff):
                self.p1_damage.append(0)

        elif len(self.p1_damage)>len(self.p2_damage):
            diff=len(self.p1_damage)-len(self.p2_damage)
            for x in range(diff):
             self.p2_damage.append(0)

        for x in range(len(self.p2_damage)):
            self.rounds.append(f"Round {x+1}")

        x_axis=np.arange(len(self.rounds))
        plot.xlabel('Rounds')
        plot.ylabel('Damage')
        plot.title("Damage According To Rounds")
        plot.bar(x_axis,height=self.p1_damage,color="orange",width=width,label=self.n1)
        plot.bar(x_axis+width,height=self.p2_damage,color="green",width=width,label=self.n2)
        plot.xticks(x_axis, self.rounds)
        plot.legend()
        plot.show()