import sys
import pygame

from ship import Ship
from weapon import Bullet

from settings import Settings

def checkEvents(ai_settings, screen, ship, bullets):
    #Responde a eventos de click o teclas
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()

        elif event.type == pygame.KEYDOWN:
            #movimiento de nave
            keyDown_events(event, ai_settings, screen, ship, bullets)
        
        elif event.type == pygame.KEYUP:
            #detecta si se presiona una tecla o no
            keyUp_events(ship, event)

        


#minifunciones para los eventos de tecla

def keyDown_events(event, ai_settings, screen, ship, bullets: pygame.sprite.Group):
    # if event.key == pygame.K_UP or event.key == pygame.K_w:
    #     ship.moving_up = True    

    if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
        ship.moving_right = True
        
    elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
        pass#ship.moving_down = True 
    elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
        ship.moving_left = True


    elif event.key == pygame.K_SPACE or event.key == pygame.K_UP or event.key == pygame.K_w:
        newBullet = Bullet(screen, ai_settings, ship)
        bullets.add(newBullet)

    elif event.key == pygame.K_q:
        sys.exit()
           

def keyUp_events(ship, event):
    # if event.key == pygame.K_UP or event.key == pygame.K_w:
    #     ship.moving_up = False
    if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
        ship.moving_right = False
        
    elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
        pass
        #ship.moving_down = False 
    elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
        ship.moving_left = False




def updateScreen(ship, ai_settings, screen, bullets: pygame.sprite.Group):
    screen.fill(ai_settings.bg_color) # cada vez que se actualiza la pantalla, se vuelve a dibujar el fondo

    for bullet in bullets:
        bullet.drawBullet()

    ship.blitme() #carga la nave
    pygame.display.flip()