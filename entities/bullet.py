# Klasa pocisku. Odpowiada za ruch, obrót grafiki i prosty hitbox.
import pygame
from constants import *
from .game_object import GameObject


# Pocisk wystrzelony przez gracza albo przeciwnika.
class Bullet(GameObject):  # klasa dla pocisku
    def __init__(self, x, y, direction, owner):
        super().__init__(
            x=x,
            y=y,
            size=BULLET_SIZE,
            image_path=BULLET_IMAGE,
            image_size=(BULLET_SIZE, BULLET_SIZE),
        )
        self.owner = owner
        self.speed = BULLET_SPEED
        self.size = BULLET_SIZE
        self.direction = direction

    # Przesuwa pocisk i usuwa go po wyjściu poza mapę.
    def update(self):  # ruch pocisku
        if self.direction == "UP":
            self.y -= self.speed
        if self.direction == "DOWN":
            self.y += self.speed
        if self.direction == "LEFT":
            self.x -= self.speed
        if self.direction == "RIGHT":
            self.x += self.speed

        if self.y < 0:
            self.active = False
        if self.y > MAP_HEIGHT:
            self.active = False
        if self.x < 0:
            self.active = False
        if self.x > MAP_WIDTH:
            self.active = False

        self.rect.x = self.x
        self.rect.y = self.y

    # Domyślne rysowanie obrazka obiektu na ekranie.
    def draw(self, screen):
        angle = ANGLES[self.direction]
        if self.direction != "LEFT":
            rotated_image = pygame.transform.rotate(self.image, angle)
        elif self.direction == "LEFT":
            rotated_image = pygame.transform.flip(self.image, 1, 0)
        new_rect = rotated_image.get_rect(center=self.rect.center)

        screen.blit(rotated_image, new_rect)

    # Zwraca listę prostokątów kolizji obiektu.
    def get_collision_rects(self):
        return [self.rect]
