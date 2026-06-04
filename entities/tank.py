# Wspólna klasa dla czołgów. Trzyma rzeczy potrzebne graczowi i przeciwnikom.
import pygame
from constants import *
from entities.game_object import GameObject
from abc import ABC, abstractmethod


# Bazowa klasa czołgu z hp, prędkością, cooldownem strzału i kierunkiem.
class Tank(GameObject):
    def __init__(self, x, y, image_path, image_size, speed, shoot_cooldown, hp):
        super().__init__(
            x=x,
            y=y,
            size=TANK_SIZE,
            image_path=image_path,
            image_size=(TANK_SIZE, TANK_SIZE),
        )

        self.speed = speed
        self.direction = "UP"
        self.shoot_cooldown = shoot_cooldown
        self.t_last_shoot = 0
        self.hp = hp
        self.rect = pygame.Rect(
            self.x + TANK_COLLISION_MARGIN,
            self.y + TANK_COLLISION_MARGIN,
            self.size - 2 * TANK_COLLISION_MARGIN,
            self.size - 2 * TANK_COLLISION_MARGIN,
        )

    @abstractmethod
    # W klasie bazowej czołgu update jest pusty, bo gracz i enemy ruszają się inaczej.
    def update(self):
        pass

    # Domyślne rysowanie obrazka obiektu na ekranie.
    def draw(self, screen):
        angle = ANGLES[self.direction]
        if self.direction != "LEFT":
            rotated_image = pygame.transform.rotate(self.image, angle)
        elif self.direction == "LEFT":
            rotated_image = pygame.transform.flip(self.image, 1, 0)
        new_rect = rotated_image.get_rect(center=self.rect.center)

        screen.blit(rotated_image, new_rect)

    # Wylicza miejsce startu pocisku zależnie od kierunku czołgu.
    def bullet_start_position(
        self,
    ):  # sprawdzanie pozycji poczatkowej pociusku na podstawie pozycji lufy gracza
        if self.direction == "UP":
            return self.x + self.size / 2 - BULLET_SIZE / 2, self.y - BULLET_SIZE / 2

        if self.direction == "DOWN":
            return (
                self.x + self.size / 2 - BULLET_SIZE / 2,
                self.y + self.size - BULLET_SIZE / 2,
            )

        if self.direction == "LEFT":
            return self.x - BULLET_SIZE / 2, self.y + self.size / 2 - BULLET_SIZE / 2

        if self.direction == "RIGHT":
            return (
                self.x + self.size - BULLET_SIZE / 2,
                self.y + self.size / 2 - BULLET_SIZE / 2,
            )
