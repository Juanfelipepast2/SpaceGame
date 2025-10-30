import pygame
from pygame.sprite import Sprite

from settings import Settings
from ship import Ship

class Bullet(Sprite):

    def __init__(self, screen, ai_settings: Settings, ship: Ship):
        super(Bullet, self).__init__()
        self.screen = screen

        #hitbox
        self.rect = pygame.Rect(0, 0, ai_settings.bullet_width, ai_settings.bullet_height )
        self.rect.centerx = ship.rect.centerx
        self.rect.top = ship.rect.top

        #valores decimales
        self.y = float(self.rect.y)
        self.color = ai_settings.bullet_color
        self.speedFactor = ai_settings.bullet_speed_factor

    def drawBullet(self):
        pygame.draw.rect(self.screen, self.color, self.rect)

    def update(self):
        """Move the bullet up the screen."""
        # Update the decimal position of the bullet.
        self.y -= self.speedFactor
        # Update the rect position.
        self.rect.y = self.y