# Klasy przeciwników. Zawierają prostą logikę AI, unikanie blokad i statystyki typów czołgów.
import pygame
from constants import *
from .tank import Tank
from abc import ABC, abstractmethod
from utils.collision import collision
import random


# Wspólna klasa dla wszystkich przeciwników.
class EnemyTank(Tank):
    def __init__(
        self,
        x,
        y,
        image_path,
        image_size,
        speed,
        shoot_cooldown,
        hp,
        target_chance_pb,
        points,
        upgrade_level=1,
    ):
        super().__init__(x, y, image_path, image_size, speed, shoot_cooldown, hp)

        self.escape_mode = False
        self.escape_start_time = 0
        self.escape_duration = ENEMY_ESCAPE_DURATION
        self.escape_start_x = None
        self.escape_start_y = None
        self.target_type = None
        self.target_chance_pb = target_chance_pb
        self.last_ai_update = 0
        self.blocked_direction = None
        self.blocked_until = 0
        self.points = points
        self.upgrade_level = upgrade_level
        self.upgrade()

    # Przesuwa przeciwnika w aktualnym kierunku i aktualizuje jego hitbox.
    def update(self):    
        if self.direction == "LEFT":
            self.x -= self.speed
        if self.direction == "RIGHT":
            self.x += self.speed
        if self.direction == "UP":
            self.y -= self.speed
        if self.direction == "DOWN":
            self.y += self.speed
    
        self.rect.x = self.x + TANK_COLLISION_MARGIN
        self.rect.y = self.y + TANK_COLLISION_MARGIN

    # Losuje nowy kierunek, ale unika chwilowo zablokowanej strony.
    def change_direction_avoiding_blocked(self, current_time):
        possible_directions = DIRECTIONS.copy()

        if (
            self.blocked_direction in possible_directions
            and current_time < self.blocked_until
        ):
            possible_directions.remove(self.blocked_direction)

        if not possible_directions:
            return

        self.direction = random.choice(possible_directions)

    # <

    # Wyznacza prosty kierunek jazdy do gracza albo bazy.
    def get_direction_to_target(self, target_x, target_y, current_time):
        if not self.is_near_grid():
            return self.direction

        dx = target_x - self.x
        dy = target_y - self.y

        diff = abs(abs(dx) - abs(dy))

        if diff < TILE_SIZE // 2:
            return self.direction

        if abs(dx) > abs(dy):
            new_direction = "RIGHT" if dx > 0 else "LEFT"
        else:
            new_direction = "DOWN" if dy > 0 else "UP"

        if (
            new_direction == self.blocked_direction
            and current_time < self.blocked_until
        ):
            return self.direction

        if new_direction != self.direction:
            self.snap_to_grid()

        return new_direction

    # Sprawdza, czy enemy jest blisko siatki kafelków i może bezpiecznie skręcić.
    def is_near_grid(self):
        x_mod = self.x % TILE_SIZE
        y_mod = self.y % TILE_SIZE

        near_x = (
            x_mod <= ENEMY_TURN_TOLERANCE or x_mod >= TILE_SIZE - ENEMY_TURN_TOLERANCE
        )
        near_y = (
            y_mod <= ENEMY_TURN_TOLERANCE or y_mod >= TILE_SIZE - ENEMY_TURN_TOLERANCE
        )

        return near_x and near_y

    # Dociąga enemy do siatki, żeby skręt nie był wykonany z przesunięciem.
    def snap_to_grid(self):
        self.x = round(self.x / TILE_SIZE) * TILE_SIZE
        self.y = round(self.y / TILE_SIZE) * TILE_SIZE

        self.rect.x = self.x + TANK_COLLISION_MARGIN
        self.rect.y = self.y + TANK_COLLISION_MARGIN

    # >

    # Losuje, czy przeciwnik ma celować w gracza czy bazę.
    def choose_target(self):
        self.target_type = random.choices(
            ["player", "base"], self.target_chance_pb, k=1
        )[0]

        return self.target_type

    # <

    # Kończy tryb ucieczki po czasie albo po przejechaniu kratki.
    def escape(self, current_time):
        escape_distance = abs(self.escape_start_x - self.x) + abs(
            self.escape_start_y - self.y
        )
        if self.escape_mode:
            if (
                current_time - self.escape_start_time >= self.escape_duration
                or escape_distance >= TILE_SIZE
            ):
                self.escape_mode = False

    # >

    # Sprawdza trafienie gracza pociskiem przeciwnika.
    def getting_hit(self, bullets):
        for bullet in bullets:
            if self.rect.colliderect(bullet.rect) and bullet.owner == "player":
                self.hp -= 1
                bullet.active = False

    # Sprawdza cooldown i losowy moment kolejnego strzału przeciwnika.
    def shooting(self, current_time):

        if current_time - self.shoot_cooldown >= self.t_last_shoot:
            self.t_last_shoot = random.randint(0, self.shoot_cooldown) + current_time
            return True

        return False

    # Nakłada poziom ulepszenia na hp, prędkość, cooldown i punkty.
    def upgrade(self):
        stats = ENEMY_UPGRADE_STATS[self.upgrade_level]

        self.hp = int(self.hp * stats["hp_mult"])
        self.speed = self.speed * stats["speed_mult"]
        self.shoot_cooldown = int(self.shoot_cooldown * stats["cooldown_mult"])
        self.points = int(self.points * stats["points_mult"])


# Najprostszy przeciwnik.
class BasicTank(EnemyTank):
    def __init__(self, x, y, upgrade_level=1):
        super().__init__(
            x,
            y,
            upgrade_level=upgrade_level,
            image_path=BASIC_TANK_IMAGE,
            image_size=None,
            speed=BASIC_TANK_SPEED,
            shoot_cooldown=BASIC_TANK_COOLDOWN,
            hp=BASIC_TANK_HP,
            target_chance_pb=[30, 70],
            points=BASIC_TANK_POINTS,
        )


# Szybszy przeciwnik.
class FastTank(EnemyTank):
    def __init__(self, x, y, upgrade_level=1):
        super().__init__(
            x,
            y,
            upgrade_level=upgrade_level,
            image_path=FAST_TANK_IMAGE,
            image_size=None,
            speed=FAST_TANK_SPEED,
            shoot_cooldown=FAST_TANK_COOLDOWN,
            hp=FAST_TANK_HP,
            target_chance_pb=[40, 30],
            points=FAST_TANK_POINTS,
        )


# Wolniejszy, ale bardziej wytrzymały przeciwnik.
class ArmoredTank(EnemyTank):
    def __init__(self, x, y, upgrade_level=1):
        super().__init__(
            x,
            y,
            upgrade_level=upgrade_level,
            image_path=ARMORED_TANK_IMAGE,
            image_size=None,
            speed=ARMORED_TANK_SPEED,
            shoot_cooldown=ARMORED_TANK_COOLDOWN,
            hp=ARMORED_TANK_HP,
            target_chance_pb=[30, 70],
            points=ARMORED_TANK_POINTS,
        )


# Przeciwnik z krótkim cooldownem strzału.
class ShooterTank(EnemyTank):
    def __init__(self, x, y, upgrade_level=1):
        super().__init__(
            x,
            y,
            upgrade_level=upgrade_level,
            image_path=SHOOTER_TANK_IMAGE,
            image_size=None,
            speed=SHOOTER_TANK_SPEED,
            shoot_cooldown=SHOOTER_TANK_COOLDOWN,
            hp=SHOOTER_TANK_HP,
            target_chance_pb=[70, 30],
            points=SHOOTER_TANK_POINTS,
        )
