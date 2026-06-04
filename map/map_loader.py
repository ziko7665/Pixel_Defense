# Zamienia tekstowy zapis mapy na obiekty kafelków, bazę oraz spawny.
import pygame
from constants import *
from .tile import BrickWall, Ice, SteelWall, Water, Bush, Base


# Czyta tekstową mapę i tworzy obiekty kafelków oraz spawny.
def text_to_map(level_map):

    walls = []
    base = None
    player_spawn = None
    enemy_spawns = []

    TILE_TYPES = {
        "B": BrickWall,
        "S": SteelWall,
        "W": Water,
        "H": Bush,
        "@": Base,
        "I": Ice,
    }

    map = level_map["map"]

    for map_row, row in enumerate(map):
        for map_col, symbol in enumerate(row):

            x = map_col * WALL_SIZE
            y = map_row * WALL_SIZE

            if symbol in TILE_TYPES:
                tile_class = TILE_TYPES[symbol]
                tile = tile_class(x, y)

                if symbol == "@":
                    base = tile

                walls.append(tile)

            if symbol == "^":
                player_spawn = (x, y)

            if symbol in TANK_SPAWN_TYPES:
                enemy_spawns.append((x, y))

    return walls, base, player_spawn, enemy_spawns
