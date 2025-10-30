import pygame


from settings import Settings



class Ship:
    def __init__(self, screen, ai_settings: Settings):
        self.screen = screen

        self.ai_settings = ai_settings

        # RECT ES UN RECTANGULO, ES DECIR, PYGAME TOMA LOS ELEMENTOS COMO RECTANGULOS, ASI COMO TRATA LA PANTALLA COMO UN RECTANGULO
        # POR LO QUE PUEDE OBTENER SUS DIMENSIONES Y PUNTOS ESTRATÉGICOS

        # colocando imagen de nave
        self.image = pygame.image.load('./img/nave-espacial.bmp')
        self.image = pygame.transform.scale(self.image, (50, 50)) # redimensiona la imagen de la nave


        #rectangulos
        self.rect = self.image.get_rect()
        self.screen_rect = screen.get_rect()



        #posicion inicial de la nave
        self.rect.centerx = self.screen_rect.centerx
        self.rect.bottom = self.screen_rect.bottom

        #centros decimales para almacenarlos temporalmente
        self.centerx = float(self.rect.centerx)
        


        #flags para movimiento
        self.moving_right = False
        self.moving_left = False

    def updatePos(self):
        #1 arriba 2 derecha 3 abajo 4 izquierda
        
        # se añade un and a cada caso de movimiento para cuando el objeto llegue al limite de la pantalla

        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.centerx += self.ai_settings.ship_speedFactor        
        
        # la posicion minima a la izda es 0
        if self.moving_left and self.rect.left > 0:
            self.centerx -= self.ai_settings.ship_speedFactor

        #actualizamos el centro del rectangulo
        self.rect.centerx = self.centerx

    def blitme(self):

        #dibuja la nave en su posicion actual
        self.screen.blit(self.image, self.rect)




