COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 5
speed_up = 0
from turtle import Turtle
import random


class CarManager:
    def __init__(self):

        self.cars = []
        self.create_cars()
        self.car_speed = STARTING_MOVE_DISTANCE



    def create_cars(self):

            car = Turtle()
            car.shape("square")
            car.shapesize(stretch_wid=1, stretch_len=2)
            car.color(random.choice(COLORS))
            car.penup()
            xcor = 305
            ycor = random.randint(-270, 270)
            car.goto(xcor, ycor)
            car.setheading(180)
            self.cars.append(car)




    def move(self):


            for car in self.cars:
                car.forward(self.car_speed)


    def increase_speed(self):
            self.car_speed += MOVE_INCREMENT


