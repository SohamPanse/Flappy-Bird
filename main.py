from subprocess import call
import random
import sys
import pygame
from pygame.locals import *
call("cls", shell=True)

"""
Title : Flappy Bird
Author : Soham Panse
Date : 1 July, 2026
Purpose : For entertainment
"""

# Global variables and Constants
FPS = 32
SCREENWIDTH = 289
SCREENHEIGHT = 511
SCREEN = pygame.display.set_mode((SCREENWIDTH, SCREENHEIGHT))
GROUNDY = SCREENHEIGHT * 0.8
GAME_SPRITES = {}
GAME_SOUNDS = {}
PLAYER = 'gallery/images/bird.png'
BACKGROUND = 'gallery/images/background.png'
PIPE = 'gallery/images/pipe.png'
MESSAGE = 'gallery/images/message.png'
BASE = 'gallery/images/base.png'

# Functions
def welcomeScreen():
    pass

def mainGame():
    pass

# Main Function
if __name__ == "__main__":

    # Initialize game
    pygame.init()
    FPSCLOCK = pygame.time.Clock()
    pygame.display.set_caption('Flappy Bird by DV')

    # Load Images
    GAME_SPRITES['numbers'] = tuple(
        pygame.image.load(f'gallery/images/{i}.png').convert_alpha() for i in range(0,10)
    )
    GAME_SPRITES['background'] = pygame.image.load(BACKGROUND).convert()
    GAME_SPRITES['player'] = pygame.image.load(PLAYER).convert_alpha()
    GAME_SPRITES['message'] = pygame.image.load(MESSAGE).convert_alpha()
    GAME_SPRITES['base'] = pygame.image.load(BASE).convert_alpha()
    GAME_SPRITES['pipe'] = (
        pygame.transform.rotate(pygame.image.load(PIPE).convert_alpha(), 180), 
        pygame.image.load(PIPE).convert_alpha()
    )

    # Load Audios
    GAME_SOUNDS['die'] = pygame.mixer.Sound('gallery/audios/die.wav')
    GAME_SOUNDS['hit'] = pygame.mixer.Sound('gallery/audios/hit.wav')
    GAME_SOUNDS['point'] = pygame.mixer.Sound('gallery/audios/point.wav')
    GAME_SOUNDS['swoosh'] = pygame.mixer.Sound('gallery/audios/swoosh.wav')
    GAME_SOUNDS['wing'] = pygame.mixer.Sound('gallery/audios/wing.wav')

    welcomeScreen()
    mainGame()
