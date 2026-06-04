# Klasa powerupa leżącego na mapie. Sam obiekt tylko się rysuje i przechowuje typ bonusu.
import pygame
from constants import *
from .game_object import GameObject


# Bonus, który gracz może zebrać z mapy.
class PowerUp(GameObject):
    def __init__(self, x, y, type):
        super().__init__(
            x,
            y,
            size=POWERUP_SIZE,
            image_path=POWERUP_IMAGES[type],
            image_size=(POWERUP_SIZE, POWERUP_SIZE),
            layer=1,
        )
        self.x = x
        self.y = y
        self.powerup_type = type
        self.active = True
        self.rect = pygame.Rect(x, y, POWERUP_SIZE, POWERUP_SIZE)

    # Domyślne rysowanie obrazka obiektu na ekranie.
    def draw(self, screen):
        screen.blit(self.image, self.rect)

    # Zwraca listę prostokątów kolizji obiektu.
    def get_collision_rects(self):
        return [self.rect]
