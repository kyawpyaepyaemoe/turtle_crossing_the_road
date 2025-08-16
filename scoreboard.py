FONT = ("Courier", 24, "normal")

from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.level = 0
        self.hideturtle()
        self.color("black")
        self.penup()
        self.goto(-270,270)
        self.display()
        
    def display(self):
        self.clear()
        self.write(f"Level : {self.level}")

    def increase_level(self):
        self.level += 1
        self.display()

    def game_over(self):
        self.goto(-50,0)
        self.write("Game Over", font = (FONT))