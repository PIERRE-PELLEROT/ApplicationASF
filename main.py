# Créé par PIERRE.PELLEROT, le 28/09/2023 en Python 3.7
import pygame as pg
from event import event
from home import Home, opponent
import sauvegarde
x = 0
y = 0
import os
import time
os.environ['SDL_VIDEO_WINDOW_POS'] = "%d,%d" % (x,y)

pg.init()
screen = pg.display.set_mode()
WIN_SIZE = screen.get_size()
clock = pg.time.Clock()
inputs = {}
home = Home(WIN_SIZE)
home.running = True
sauvegarde.load_events(home, home.events)

while home.running:
    clock.tick(1000)
    home.inputs = event(inputs)



    home.step(screen)

    pg.display.flip()
    home.SCR_SIZE = screen.get_size()


pg.quit()
