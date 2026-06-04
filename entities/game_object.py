# Bazowy obiekt gry. Zawiera wspólne pola typu pozycja, obrazek, rect i warstwa rysowania.
import pygame
from constants import *
from abc import ABC, abstractmethod


# Wspólna baza dla kafelków, czołgów, pocisków i powerupów.
class GameObject(ABC):
    def __init__(self, x, y, size, image_path, image_size, layer=1):
        self.x = x
        self.y = y
        self.rect = pygame.Rect(x, y, size, size)
        self.size = size
        self.active = True
        self.image_size = image_size
        self.image = pygame.image.load(image_path).convert_alpha()
        self.image = pygame.transform.scale(self.image, self.image_size)
        self.layer = layer

    # Domyślna aktualizacja. Klasy potomne mogą ją nadpisać.
    def update(self):
        pass

    @abstractmethod
    # Domyślne rysowanie obrazka obiektu na ekranie.
    def draw(self, screen):
        pass

    # Zwraca listę prostokątów kolizji obiektu.
    def get_collision_rects(self):
        return [self.rect]
