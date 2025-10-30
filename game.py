import sys
import pygame

from settings import Settings
from ship import Ship
import gameFunctions as gf
from pygame.sprite import Group

def run_game():
    pygame.init()
    ai_settings = Settings()
    screen = pygame.display.set_mode((ai_settings.screen_width, ai_settings.screen_height))
    pygame.display.set_caption("Alien Invasion")

    #hace la nava
    ship = Ship(screen, ai_settings)

    #grupo de balas
    bullets = Group()



    # el ciclo del juego

    while True:
        gf.checkEvents(ai_settings, screen, ship, bullets)
        ship.updatePos()
        bullets.update()

        #BORRAMOS LAS BALAS SIN USAR
        for bullet in bullets.copy():
            if bullet.rect.bottom <= 0:
                bullets.remove(bullet)
        print(len(bullets))

        gf.updateScreen(ship, ai_settings, screen, bullets)
        

        
run_game()