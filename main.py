import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard
import random

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

game_is_on = True
player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()


screen.listen()
screen.colormode(255)
screen.onkey(key="Up",fun=player.move)

while game_is_on:
    time.sleep(0.1)
    screen.update()

    if random.randint(1, 6) == 1:  # 1 in 6 chance per frame
        car_manager.create_cars()

    car_manager.move()
    if player.ycor()>= 280:
        player.game_restart()
        scoreboard.increase_level()
        car_manager.increase_speed()

    for car in car_manager.cars:
        if player.distance(car)<20:
            game_is_on = False
            scoreboard.game_over()



screen.exitonclick()