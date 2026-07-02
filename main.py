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
def isCollide(playerX, playerY, upperPipes, lowerPipes):
    if playerY > GROUNDY - 25 or playerY < 0:
        GAME_SOUNDS['hit'].play()
        return True
    
    for pipe in upperPipes:
        pipeHeight = GAME_SPRITES['pipe'][0].get_height()
        if (playerY < pipeHeight + pipe['y'] and abs(playerX - pipe['x']) < GAME_SPRITES['pipe'][0].get_width()):
            GAME_SOUNDS['hit'].play()
            return True

    for pipe in lowerPipes:
        playerHeight = GAME_SPRITES['player'].get_height()
        if (playerY + playerHeight > pipe['y']) and (abs(playerX - pipe['x']) < GAME_SPRITES['pipe'][0].get_width()):
            GAME_SOUNDS['hit'].play()
            return True
    return False

def getRandomPipe():
    """
    Generate positions of 2 pipes blitting on the screen
    """

    pipeHeight = GAME_SPRITES['pipe'][0].get_height()
    offset = SCREENHEIGHT/3
    y2 = offset + random.randrange(0, int(SCREENHEIGHT - GAME_SPRITES['base'].get_height() - 1.2*offset))
    pipeX = SCREENWIDTH + 10
    y1 = pipeHeight - y2 + offset
    return [{'x': pipeX, 'y': -y1}, {'x': pipeX, 'y': y2}]

def welcomeScreen():
    """
    Shows a welcome screen to the player
    """

    playerx = int(SCREENWIDTH/5)
    playery = int((SCREENHEIGHT - GAME_SPRITES['player'].get_height())/2)
    messagex = int((SCREENHEIGHT - GAME_SPRITES['message'].get_width())/2)-110
    messagey = int(SCREENHEIGHT*0.13)
    basex = 0
    bgcorrectiony = -165
    while (True):
        for event in pygame.event.get():
            if (event.type == QUIT or (event.type == KEYDOWN and event.key == K_ESCAPE)):
                pygame.quit()
                sys.exit()
            elif (event.type == KEYDOWN and (event.key == K_UP or event.key == K_SPACE)):
                return
            else:
                SCREEN.blit(GAME_SPRITES['background'], (0, bgcorrectiony))
                SCREEN.blit(GAME_SPRITES['player'], (playerx, playery))
                SCREEN.blit(GAME_SPRITES['base'], (basex,GROUNDY))
                SCREEN.blit(GAME_SPRITES['message'], (messagex,messagey))
                pygame.display.update()
                FPSCLOCK.tick(FPS)

def mainGame():
    score = 0
    playerx = int(SCREENWIDTH/5)
    playery = int(SCREENWIDTH/2)
    basex = 0
    bgcorrectiony = -165

    newPipe1 = getRandomPipe()
    newPipe2 = getRandomPipe()

    upperPipes = [
        {'x': SCREENWIDTH+200, 'y': newPipe1[0]['y']},
        {'x': SCREENWIDTH+200+(SCREENWIDTH/2), 'y': newPipe2[0]['y']},
    ]

    lowerPipes = [
        {'x': SCREENWIDTH+200, 'y': newPipe1[1]['y']},
        {'x': SCREENWIDTH+200+(SCREENWIDTH/2), 'y': newPipe2[1]['y']},
    ]

    pipeVelX = -4
    playerVelY = -9
    playerMaxVelY = 10
    playerMinVelY = -8
    playerAccY = 1

    playerFlapVel = -8
    playerFlapped = False

    while (True):
        for event in pygame.event.get():
            if (event.type == QUIT or (event.type == KEYDOWN and event.key == K_ESCAPE)):
                pygame.quit()
                sys.exit()
            if (event.type == KEYDOWN) and (event.key == K_UP or event.key == K_SPACE):
                if (playery > 0):
                    playerVelY = playerFlapVel
                    playerFlapped = True
                    GAME_SOUNDS['wing'].play()
        crashTest = isCollide(playerx, playery, upperPipes, lowerPipes)
        if crashTest:
            welcomeScreen()
            mainGame()

        playerMidPos = playerx + GAME_SPRITES['player'].get_width()/2
        for pipes in upperPipes:
            pipeMidPos = pipes['x'] + GAME_SPRITES['pipe'][0].get_width()/2
            if (pipeMidPos <= playerMidPos and playerMidPos < pipeMidPos+4):
                score+=1
                print(f"Your score is {score}")
                GAME_SOUNDS['point'].play()
        
        if (playerVelY < playerMaxVelY and not playerFlapped):
            playerVelY += playerAccY
        
        if (playerFlapped):
            playerFlapped = False
        playerHeight = GAME_SPRITES['player'].get_height()
        playery += min(playerVelY, GROUNDY - playery - playerHeight)

        for upperPipe, lowerPipe in zip(upperPipes, lowerPipes):
            upperPipe['x'] += pipeVelX
            lowerPipe['x'] += pipeVelX

        if (0 < upperPipes[0]['x'] and upperPipes[0]['x'] < 5):
            newPipe = getRandomPipe()
            upperPipes.append(newPipe[0])
            lowerPipes.append(newPipe[1])
        
        if (upperPipes[0]['x'] < -GAME_SPRITES['pipe'][0].get_width()):
            upperPipes.pop(0)
            lowerPipes.pop(0)

        SCREEN.blit(GAME_SPRITES['background'], (0, bgcorrectiony))
        for upperPipe, lowerPipe in zip(upperPipes, lowerPipes):
            SCREEN.blit(GAME_SPRITES['pipe'][0], (upperPipe['x'], upperPipe['y']))
            SCREEN.blit(GAME_SPRITES['pipe'][1], (lowerPipe['x'], lowerPipe['y']))
        
        SCREEN.blit(GAME_SPRITES['base'], (basex, GROUNDY))
        SCREEN.blit(GAME_SPRITES['player'], (playerx, playery))
        myDigits = [int(x) for x in list(str(score))]
        width = 0
        for digit in myDigits:
            width += GAME_SPRITES['numbers'][digit].get_width()
        Xoffset = (SCREENWIDTH - width)/2

        for digit in myDigits:
            SCREEN.blit(GAME_SPRITES['numbers'][digit], (Xoffset, SCREENHEIGHT*0.12))
            Xoffset += GAME_SPRITES['numbers'][digit].get_width()
        pygame.display.update()
        FPSCLOCK.tick(FPS) 

# Main Function
if __name__ == "__main__":

    # Initialize game
    pygame.init()
    FPSCLOCK = pygame.time.Clock()
    pygame.display.set_caption('Flappy Bird by DV')

    # Load Images
    GAME_SPRITES['numbers'] = tuple(
        # pygame.transform.scale(pygame.image.load(f'gallery/images/{i}.png').convert_alpha(), (30, 30)) for i in range(0,10)
        pygame.transform.scale(pygame.image.load(f'gallery/images/{i}.png').convert_alpha(), (30, 30)) if i != 0 else pygame.transform.scale(pygame.image.load(f'gallery/images/{i}.png').convert_alpha(), (20, 30)) for i in range(0,10)
    )
    GAME_SPRITES['background'] = pygame.image.load(BACKGROUND).convert()
    GAME_SPRITES['player'] = pygame.transform.scale(pygame.image.load(PLAYER).convert_alpha(), (30, 15))
    GAME_SPRITES['message'] = pygame.image.load(MESSAGE).convert_alpha()
    GAME_SPRITES['base'] = pygame.image.load(BASE).convert_alpha()
    GAME_SPRITES['pipe'] = (
        pygame.transform.scale(pygame.transform.rotate(pygame.image.load(PIPE).convert_alpha(), 180), (60, 300)),
        pygame.transform.scale(pygame.image.load(PIPE).convert_alpha(), (60, 300))
    )

    # Load Audios
    GAME_SOUNDS['die'] = pygame.mixer.Sound('gallery/audios/die.wav')
    GAME_SOUNDS['hit'] = pygame.mixer.Sound('gallery/audios/hit.wav')
    GAME_SOUNDS['point'] = pygame.mixer.Sound('gallery/audios/point.wav')
    GAME_SOUNDS['swoosh'] = pygame.mixer.Sound('gallery/audios/swoosh.wav')
    GAME_SOUNDS['wing'] = pygame.mixer.Sound('gallery/audios/wing.wav')

    welcomeScreen()
    mainGame()
