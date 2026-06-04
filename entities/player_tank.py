# Klasa czołgu gracza. Obsługuje ruch, strzelanie pośrednio przez Environment, trafienia i ślizg na lodzie.
import pygame
from constants import *
from .tank import Tank


# Czołg sterowany przez gracza.
class PlayerTank(Tank):  # klasa gracza

    def __init__(self, x, y):
        super().__init__(
            x=x,
            y=y,
            image_path=PLAYER_IMAGE,
            image_size=None,
            speed=PLAYER_SPEED,
            shoot_cooldown=PLAYER_COOLDOWN,
            hp=PLAYER_HP,
        )
        self.lives = PLAYER_LIVES
        self.last_move_direction = self.direction
        self.sliding = False
        self.slide_start_time = 0
        self.slide_duration = ICE_SLIDE_DURATION
        self.can_start_slide = True
        self.pressed_directions = []

        self.shield_active = False
        self.shield_end_time = 0
        self.speed_boost_active = False
        self.speed_boost_end_time = 0
        self.rapid_fire_active = False
        self.rapid_fire_end_time = 0

    def update(
        self,
    ):  # Poruszanie się przyciskami WASD i w tym sprawdzanie czy nie wyszedl za ekran

        moving = False

        if self.pressed_directions:
            move_direction = self.pressed_directions[-1]
            moving = True
        else:
            move_direction = None

        if move_direction == "LEFT" and self.x > 0:
            self.x -= self.speed
            self.direction = "LEFT"
            self.last_move_direction = "LEFT"

        elif move_direction == "RIGHT" and self.x + self.size < MAP_WIDTH:
            self.x += self.speed
            self.direction = "RIGHT"
            self.last_move_direction = "RIGHT"

        elif move_direction == "UP" and self.y > 0:
            self.y -= self.speed
            self.direction = "UP"
            self.last_move_direction = "UP"

        elif move_direction == "DOWN" and self.y + self.size < MAP_HEIGHT:
            self.y += self.speed
            self.direction = "DOWN"
            self.last_move_direction = "DOWN"

        if moving:
            self.can_start_slide = True
            self.sliding = False

        if self.sliding and not moving:
            if self.direction == "LEFT" and self.x > 0:
                self.x -= self.speed
            elif self.direction == "RIGHT" and self.x + self.size < MAP_WIDTH:
                self.x += self.speed
            elif self.direction == "UP" and self.y > 0:
                self.y -= self.speed
            elif self.direction == "DOWN" and self.y + self.size < MAP_HEIGHT:
                self.y += self.speed

        self.rect.x = self.x + TANK_COLLISION_MARGIN
        self.rect.y = self.y + TANK_COLLISION_MARGIN

        return moving

    # <
    def add_pressed_direction(self, direction):
        if direction in self.pressed_directions:
            self.pressed_directions.remove(direction)

        self.pressed_directions.append(direction)

    # Usuwa kierunek po puszczeniu klawisza.
    def remove_pressed_direction(self, direction):
        if direction in self.pressed_directions:
            self.pressed_directions.remove(direction)

    # >
    def getting_hit(self, bullets):
        for bullet in bullets:
            if self.rect.colliderect(bullet.rect) and bullet.owner == "enemy":
                if self.shield_active:
                    bullet.active = False
                    return True
                else:
                    self.hp -= 1
                    bullet.active = False
                    return True
        return False

    # Uruchamia i kończy poślizg gracza na lodzie.
    def update_slide(self, on_ice, moving, current_time):
        if moving:
            self.sliding = False
            self.can_start_slide = True
            return

        if (
            on_ice
            and not self.sliding
            and self.can_start_slide
            and self.last_move_direction is not None
        ):
            self.sliding = True
            self.can_start_slide = False
            self.slide_start_time = current_time
            self.direction = self.last_move_direction

        if self.sliding:
            if current_time - self.slide_start_time >= self.slide_duration:
                self.sliding = False
