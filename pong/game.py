"""an arrow that gets bigger with each click"""

from dataclasses import dataclass

import canvas

import pygame

app_size = (400, 300)

BALLRADIUS = 15
#x speed
SPEED1 = 4
#y speed
SPEED2 = 5
STEP = 10

@dataclass
class State:
    ballx: float = 200
    bally: float = 150
    velocityx: float = 8
    velocityy: float = 8
    rectyL: float= 150
    rectyR: float = 150
    uphelp: bool = False

def setup():
    return State()


def draw(screen:pygame.Surface, state:State):
    screen.fill("black")
    
    #ball
    canvas.circle(screen, "white", (state.ballx,state.bally), BALLRADIUS)
    
    #left paddle
    canvas.rect(screen, "white", (10, state.rectyL, 10, 50))

    #right paddle
    canvas.rect(screen, "white", (380, state.bally, 10, 50))
    

def on_tick(state: State, dt: float):
    if state.ballx + BALLRADIUS >= 400:
        state.velocityx = -SPEED1
    if state.ballx - BALLRADIUS <= 0:
        state.velocityx = SPEED1
    
    state.ballx = state.ballx + state.velocityx

    if state.bally - BALLRADIUS <=0:
        state.velocityy = SPEED2
    if state.bally + BALLRADIUS >=300:
        state.velocityy = -SPEED2


    state.bally = state.bally + state.velocityy


def on_key_down(state: State, key):
    if key == pygame.K_UP:
        state.rectyL = state.rectyL - STEP
    if key == pygame.K_DOWN:
        state.rectyL = state.rectyL + STEP

        
     

    
    
    
        
    


         

   