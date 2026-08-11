import pgzrun
import random

WIDTH = 400
HEIGHT = 400
a = Actor("mango")
a.x = 200
a.y = 300
message = "MangoClicked"
color = "yellow"
score = 0
Hits = 0
Misses = 0
def draw():
    screen.fill(color)
    screen.draw.text(message,(100, 5), color = "orange", fontsize = 50)
    a.draw()
    screen.draw.text(("Score: " + str(score)),(120, 350), color = "orange", fontsize = 40)
    screen.draw.text(("Hits: " + str(Hits)),(25,350), color = "green", fontsize = 40)
    screen.draw.text(("Misses: " + str(Misses)),(250,350), color = "orange", fontsize = 40)
def on_mouse_down(pos):
    global message, color, score, Hits, Misses
    if a.collidepoint(pos):
        WIDTH_random = random.randint(50, 350)
        HEIGHT_random = random.randint(50, 350)
        a.x = WIDTH_random
        a.y = HEIGHT_random
        message = "Good shot!"
        color = "yellow"
        screen.fill(color)
        score = score + 1
        Hits = Hits+1
    else:
        message = "Try again!"
        color = "red"
        screen.fill(color)
        score = score -1
        Misses = Misses+1
pgzrun.go()