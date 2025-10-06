import pgzrun
from random import randint

TITLE = "Good Shot"
WIDTH = 500
HEIGHT = 500

message = ""
alien = Actor("alien.png")

def place_alien():
    alien.x = randint(10,490)
    alien.y = randint(10,490)



def draw():
    screen.clear
    screen.fill((122,22,67))
    alien.draw()
    screen.draw.text(message,center = (400,10),fontsize = 25)


def on_mouse_down(pos):
    global message 
    if alien.collidepoint(pos):
        place_alien()
        message = "Good Shot"
    else:
        message = "You Missed"



place_alien()
pgzrun.go()
