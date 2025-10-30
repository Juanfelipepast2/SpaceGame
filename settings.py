# esto sirve para almacenar configuraciones sin tener que usar un archivo externo
# o quemar en código

class Settings():
    def __init__(self):
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (2, 10, 70)
 

        #configuraciones de nave
        #velocidad
        self.ship_speedFactor = 1.5


        #balas
        # Bullet settings
        self.bullet_speed_factor = 1
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = 60, 60, 60