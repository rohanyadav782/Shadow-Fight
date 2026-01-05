from turtle import Turtle

class Gui:
    def __init__(self):
        self.font=("Times New Roman", 30, "bold")
        self.writer = Turtle()

    def setup(self):
        self.writer.hideturtle()
        self.writer.penup()

        self.writer.setpos(-390, 60)
        self.writer.color("purple")
        self.writer.write("PLAYER 1", font=self.font)

        self.writer.setpos(-390, -190)
        self.writer.write("press 'a' for fire", font=("Comic Sans MS",20,"bold"))

        self.writer.color("red")
        self.writer.setpos(180, 60)
        self.writer.write("PLAYER 2", font=self.font)

        self.writer.setpos(155, -190)
        self.writer.write("press 'k' for fire", font=("Comic Sans MS", 20, "bold"))
        self.writer.color("blue")

        self.writer.setpos(0, -260)
        self.writer.write("----: HEALTH :---- ", font=self.font, align="center")
        self.writer.color("navy")

        self.writer.setpos(0, 200)
        self.writer.write("---: SHADOW FIGHT :---", font=self.font, align="center")
