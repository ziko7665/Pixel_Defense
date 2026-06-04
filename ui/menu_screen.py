# Ekran menu głównego z tłem i przyciskami.
import pygame
from constants import *
from .buttons import Button


# Menu główne gry.
class MenuScreen:
    # Ładuje tło menu i tworzy przyciski PLAY oraz QUIT.
    def __init__(self):

        self.image = pygame.image.load(MENU_BACKGROUND).convert_alpha()
        self.image = pygame.transform.scale(self.image, (SCREEN_WIDTH, SCREEN_HEIGHT))

        self.element_pos = {
            "play": (170, 165),
            "quit": (170, 230),
        }

        self.play_button = Button(
            "PLAY",
            self.element_pos["play"][0],
            self.element_pos["play"][1],
        )

        self.quit_button = Button(
            "QUIT",
            self.element_pos["quit"][0],
            self.element_pos["quit"][1],
        )

    # Domyślne rysowanie obrazka obiektu na ekranie.
    def draw(self, screen):
        screen.blit(self.image, (0, 0))
        self.play_button.draw(screen)
        self.quit_button.draw(screen)

    def handle_events(self, events):
        for event in events:
            if self.play_button.is_clicked(event):
                return "start"
            if self.quit_button.is_clicked(event):
                return "quit"
        return None
