# System powerupów. Odpowiada za spawn, zebranie i działanie bonusów.
import pygame
import random
from constants import *
from entities.powerup import PowerUp


# Sprawdza zebranie powerupa przez gracza.
def update_powerups(environment, current_time):
    # Sprawdza, czy gracz zebrał powerupa i usuwa go z mapy po zebraniu.
    for powerup in environment.powerups:
        if environment.player.rect.colliderect(powerup.rect):
            apply_powerup(environment, powerup.powerup_type, current_time)
            powerup.active = False

    environment.powerups = [
        powerup for powerup in environment.powerups if powerup.active
    ]


# Wyłącza czasowe buffy po upływie ich czasu.
def update_powerups_effects(environment, current_time):
    # Pilnuje końca działania czasowych powerupów.
    player = environment.player

    if player.shield_active and current_time >= player.shield_end_time:
        player.shield_active = False

    if current_time >= player.speed_boost_end_time:
        player.speed = PLAYER_SPEED
        player.speed_boost_active = False

    if current_time >= player.rapid_fire_end_time:
        player.shoot_cooldown = PLAYER_COOLDOWN
        player.rapid_fire_active = False


# Wykonuje efekt konkretnego powerupa.
def apply_powerup(environment, powerup_type, current_time):
    # Nakłada efekt zebranego powerupa na gracza albo przeciwników.
    player = environment.player

    if powerup_type == "shield":
        environment.sound_system.play_sound("powerup")
        player.shield_active = True
        player.shield_end_time = current_time + SHIELD_DURATION

    elif powerup_type == "speed_boost":
        environment.sound_system.play_sound("powerup")
        player.speed = PLAYER_SPEED + SPEED_BOOST_VALUE
        player.speed_boost_end_time = current_time + SPEED_BOOST_DURATION
        player.speed_boost_active = True

    elif powerup_type == "rapid_fire":
        environment.sound_system.play_sound("powerup")
        player.shoot_cooldown = RAPID_FIRE_COOLDOWN
        player.rapid_fire_end_time = current_time + RAPID_FIRE_DURATION
        player.rapid_fire_active = True

    elif powerup_type == "extra_life":
        environment.sound_system.play_sound("powerup")
        player.lives += 1

    elif powerup_type == "bomb":
        environment.sound_system.play_sound("explosion")
        environment.start_animation(environment.bomb_frames, 0, 0)
        for enemy in environment.enemies:
            environment.score += enemy.points
            enemy.active = False

        environment.enemies = [enemy for enemy in environment.enemies if enemy.active]


# Losuje i ustawia powerupa w wolnym miejscu mapy.
def powerup_spawn(environment):
    # Losuje typ powerupa i próbuje znaleźć dla niego wolne miejsce na mapie.
    powerup_type = random.choices(
        POWERUP_TYPES, weights=list(POWERUP_SPAWN_CHANCES.values()), k=1
    )[0]

    for _ in range(30):
        col = random.randint(0, MAP_WIDTH // TILE_SIZE - 1)
        row = random.randint(
            MAP_HEIGHT // 2 // TILE_SIZE - 1, MAP_HEIGHT // TILE_SIZE - 1
        )

        x = col * TILE_SIZE
        y = row * TILE_SIZE

        if not is_powerup_spawn_blocked(environment, x, y):
            environment.powerups.append(PowerUp(x, y, powerup_type))
            return


# Sprawdza próg punktów i odpala spawn powerupa.
def spawn_powerup_by_score(environment):
    # Spawnuje powerupa po przekroczeniu kolejnego progu punktów.
    if environment.score >= environment.next_powerup_score:
        powerup_spawn(environment)
        environment.next_powerup_score += POWERUP_SCORE_STEP


# Sprawdza, czy powerup może pojawić się w danym miejscu.
def is_powerup_spawn_blocked(environment, x, y):
    # Sprawdza, czy w danym miejscu można bezpiecznie postawić powerupa.
    powerup_rect = pygame.Rect(x, y, POWERUP_SIZE, POWERUP_SIZE)

    for tile in environment.map:
        if tile.blocks_t and powerup_rect.colliderect(tile.rect):
            return True

    for enemy in environment.enemies:
        if powerup_rect.colliderect(enemy.rect):
            return True

    for powerup in environment.powerups:
        if powerup_rect.colliderect(powerup.rect):
            return True

    if powerup_rect.colliderect(environment.player.rect):
        return True

    return False
