# Klasy kafelków mapy. Każdy typ pola ma swoje blokowanie, warstwę i reakcję na pocisk.
import pygame
from constants import *
from entities.game_object import GameObject
from abc import ABC, abstractmethod


# ====================================================KLASA=BAZOWA=KAFELKA=============================================================
class Tile(GameObject):
    def __init__(
        self,
        x,
        y,
        image_path,
        image_size,
        blocks_t,
        blocks_b,
        destroyable,
        hp,
        layer,
        effect=None,
    ):
        super().__init__(
            x=x,
            y=y,
            size=TILE_SIZE,
            image_path=image_path,
            image_size=image_size,
            layer=layer,
        )
        self.blocks_t = blocks_t
        self.blocks_b = blocks_b
        self.destroyable = destroyable
        self.hp = hp
        self.effect = effect

    # Domyślne rysowanie obrazka obiektu na ekranie.
    def draw(self, screen):

        screen.blit(self.image, self.rect)

    # Domyślna reakcja kafelka na trafienie pociskiem.
    def getting_hit(self, bullet):

        if not self.blocks_b:
            return False

        if self.rect.colliderect(bullet.rect):
            if self.destroyable:
                self.active = False
            return True

        return False

    # Zwraca listę prostokątów kolizji obiektu.
    def get_collision_rects(self):
        if self.blocks_t:
            return [self.rect]
        return []


# ========================================================ŚCIANA=Z=CEGŁY===============================================================


# Zniszczalna ceglana ściana podzielona na cztery części.
class BrickWall(Tile):
    def __init__(self, x, y):
        super().__init__(
            x=x,
            y=y,
            image_path=BRICK_WALL_IMAGE,
            image_size=(WALL_PART_SIZE, WALL_PART_SIZE),
            blocks_t=True,
            blocks_b=True,
            destroyable=True,
            hp=1,
            layer=1,
        )
        self.parts = [[True, True], [True, True]]

    # <
    def draw(self, screen):
        for row in range(2):
            for col in range(2):
                if self.parts[row][col]:
                    x = self.x + col * WALL_PART_SIZE
                    y = self.y + row * WALL_PART_SIZE
                    screen.blit(self.image, (x, y))

    # Domyślna reakcja kafelka na trafienie pociskiem.
    def getting_hit(self, bullet):
        for row in range(2):
            for col in range(2):
                if self.parts[row][col]:
                    part_rect = pygame.Rect(
                        self.x + col * WALL_PART_SIZE,
                        self.y + row * WALL_PART_SIZE,
                        WALL_PART_SIZE,
                        WALL_PART_SIZE,
                    )

                    if bullet.rect.colliderect(part_rect):
                        self.parts[row][col] = False

                        if not any(any(row) for row in self.parts):
                            self.active = False

                        return True

        return False

    # Zwraca listę prostokątów kolizji obiektu.
    def get_collision_rects(self):
        rects = []

        for row in range(2):
            for col in range(2):
                if self.parts[row][col]:
                    rects.append(
                        pygame.Rect(
                            self.x + col * WALL_PART_SIZE,
                            self.y + row * WALL_PART_SIZE,
                            WALL_PART_SIZE,
                            WALL_PART_SIZE,
                        )
                    )

        return rects


# >

# =========================================================ŚCIANA=ZE=STALI===============================================================


# Niezniszczalna stalowa ściana.
class SteelWall(Tile):
    def __init__(self, x, y):
        super().__init__(
            x=x,
            y=y,
            image_path=STEEL_WALL_IMAGE,
            image_size=(TILE_SIZE, TILE_SIZE),
            blocks_t=True,
            blocks_b=True,
            destroyable=False,
            hp=999,
            layer=1,
        )


# ============================================================BLOK=WODY==============================================================


# Woda blokuje czołgi, ale nie musi zasłaniać całej gry.
class Water(Tile):
    def __init__(self, x, y):
        super().__init__(
            x=x,
            y=y,
            image_path=WATER_IMAGE,
            image_size=(TILE_SIZE, TILE_SIZE),
            blocks_t=True,
            blocks_b=False,
            destroyable=False,
            hp=999,
            layer=1,
        )


# ===========================================================BLOK=KRZAKA===============================================================


# Krzak rysowany na górnej warstwie, żeby zasłaniał czołgi.
class Bush(Tile):
    def __init__(self, x, y):
        super().__init__(
            x=x,
            y=y,
            image_path=BUSH_IMAGE,
            image_size=(TILE_SIZE, TILE_SIZE),
            blocks_t=False,
            blocks_b=False,
            destroyable=False,
            hp=999,
            layer=3,
        )


# ==============================================================BLOK=BAZY=====================================================================
class Base(Tile):
    def __init__(self, x, y):
        super().__init__(
            x=x,
            y=y,
            image_path=BASE_IMAGE,
            image_size=(TILE_SIZE, TILE_SIZE),
            blocks_t=True,
            blocks_b=True,
            destroyable=True,
            hp=1,
            layer=1,
        )

    # Domyślna reakcja kafelka na trafienie pociskiem.
    def getting_hit(self, bullet):
        if self.rect.colliderect(bullet.rect) and bullet.owner == "enemy":
            self.active = False
            return True
        else:
            return False


# Lód, po którym gracz może się ślizgać.
class Ice(Tile):
    def __init__(self, x, y):
        super().__init__(
            x=x,
            y=y,
            image_path=ICE_IMAGE,
            image_size=(TILE_SIZE, TILE_SIZE),
            blocks_t=False,
            blocks_b=False,
            destroyable=False,
            hp=999,
            layer=0,
            effect="ice",
        )
