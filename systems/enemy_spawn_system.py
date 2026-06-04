# System spawnowania przeciwników. Tworzy enemy z puli i pilnuje wolnego miejsca.
import pygame
import random
from constants import *
from entities import BasicTank, FastTank, ArmoredTank, ShooterTank


ENEMY_CLASSES = {
    "BasicTank": BasicTank,
    "FastTank": FastTank,
    "ArmoredTank": ArmoredTank,
    "ShooterTank": ShooterTank,
}


# Tworzy przeciwnika konkretnego typu i poziomu ulepszenia.
def create_enemy(enemy_type, level, x, y):
    # Tworzy obiekt przeciwnika na podstawie nazwy typu zapisanej w levelu.
    enemy_class = ENEMY_CLASSES[enemy_type]
    return enemy_class(x, y, level)


# Spawnuje przeciwnika, jeśli jest miejsce, pula nie jest pusta i minął cooldown.
def spawn_enemy_if_possible(environment, current_time):
    # Spawnuje przeciwnika, jeśli limit na mapie i cooldown na to pozwalają.
    if (
        len(environment.enemies) < environment.max_enemies
        and len(environment.enemy_pool) > 0
        and current_time - environment.last_enemy_spawn >= environment.enemy_spawn_cooldown
    ):
        x, y = random.choice(environment.enemy_spawns)

        spawning_enemy, level = environment.enemy_pool[0]
        if not is_spawn_blocked(environment, x, y):

            del environment.enemy_pool[0]

            enemy = create_enemy(spawning_enemy, level, x, y)

            target = enemy.choose_target()

            if target == "player":
                enemy.direction = enemy.get_direction_to_target(
                    environment.player.x, environment.player.y, current_time
                )
            elif target == "base":
                enemy.direction = enemy.get_direction_to_target(
                    environment.base.x, environment.base.y, current_time
                )

            environment.enemies.append(enemy)
            environment.last_enemy_spawn = current_time


# Sprawdza, czy spawn enemy jest zajęty przez przeszkodę, gracza albo innego enemy.
def is_spawn_blocked(environment, x, y):
    # Sprawdza, czy spawn przeciwnika nie jest zajęty przez gracza albo innego enemy.
    spawn_rect = pygame.Rect(x, y, TILE_SIZE, TILE_SIZE)

    for enemy in environment.enemies:
        if spawn_rect.colliderect(enemy.rect):
            return True

    if spawn_rect.colliderect(environment.player.rect):
        return True

    return False
