# Małe funkcje pomocnicze do kolizji, wykrywania krawędzi mapy i lodu.
import pygame

from constants import MAP_HEIGHT, MAP_WIDTH


# Sprawdza kolizję obiektu z listą innych obiektów.
def collision(list_of_something, entity):
    for thing in list_of_something:
        for rect in thing.get_collision_rects():
            if entity.rect.colliderect(rect):
                return True, thing

    return False, None


# Sprawdza, czy obiekt wyszedł poza granice mapy.
def is_outside_map(entity):
    return (
        entity.x < 0
        or entity.y < 0
        or entity.x + entity.size > MAP_WIDTH
        or entity.y + entity.size > MAP_HEIGHT
    )


# Zwraca kierunek, w którym obiekt wyszedł poza mapę.
def get_outside_direction(entity):
    if entity.x < 0:
        return "LEFT"

    if entity.x + entity.size > MAP_WIDTH:
        return "RIGHT"

    if entity.y < 0:
        return "UP"

    if entity.y + entity.size > MAP_HEIGHT:
        return "DOWN"

    return None


# Sprawdza, czy środek obiektu znajduje się na kafelku lodu.
def is_entity_on_ice(tiles, entity):
    for tile in tiles:
        if tile.rect.collidepoint(entity.rect.center):
            if tile.effect == "ice":
                return True
    return False
