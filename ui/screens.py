# Wspólna baza dla prostych ekranów z obrazkiem i trzema przyciskami.
import pygame
from constants import *
from .buttons import ButtonScreen


# Baza dla ekranów pauzy, zwycięstwa i przegranej.
class BaseScreen:
    def __init__(
        self,
        button_names,
        button_first_y,
        image,
        image_width,
        image_y,
        state_1,
        state_2,
        state_3,
    ):
        self.button_names = button_names
        self.button_first_y = button_first_y
        self.image = image
        self.image_width = image_width
        self.image_y = image_y
        self.state_1 = state_1
        self.state_2 = state_2
        self.state_3 = state_3
        self.button_screen = ButtonScreen()
        self.button_screen.create_buttons(self.button_names, self.button_first_y)

    # Domyślne rysowanie obrazka obiektu na ekranie.
    def draw(self, screen):
        image, image_rect = self.set_screen_image(
            self.image, self.image_width, self.image_y
        )
        screen.blit(image, image_rect)
        self.button_screen.draw_buttons(screen)

    def handle_events(self, events):
        clicked = self.button_screen.get_clicked_button(events)

        actions = {
            self.button_names[0].lower(): self.state_1,
            self.button_names[1].lower(): self.state_2,
            self.button_names[2].lower(): self.state_3,
        }

        return actions.get(clicked)

    # Ładuje, skaluje i ustawia obrazek ekranu.
    def set_screen_image(self, image, image_width, image_y):
        image = pygame.image.load(image).convert_alpha()

        original_width = image.get_width()
        original_height = image.get_height()

        image_width = image_width
        image_height = int(original_height * image_width / original_width)

        image = pygame.transform.scale(image, (image_width, image_height))

        image_rect = image.get_rect()
        image_rect.centerx = SCREEN_WIDTH // 2
        image_rect.y = image_y

        return image, image_rect


# Ekran pauzy.
class PauseScreen(BaseScreen):
    # Ustawia przyciski i grafikę ekranu pauzy.
    def __init__(self):
        super().__init__(
            button_names=["RESUME", "MENU", "QUIT"],
            button_first_y=BUTTON_FIRST_PAUSE_Y,
            image=PAUSE_IMAGE,
            image_width=PAUSE_WIDTH,
            image_y=PAUSE_Y,
            state_1="resume",
            state_2="menu",
            state_3="quit",
        )


# Ekran zwycięstwa.
class VictoryScreen(BaseScreen):
    # Ustawia przyciski i grafikę ekranu zwycięstwa.
    def __init__(self):
        super().__init__(
            button_names=["PLAY AGAIN", "MENU", "QUIT"],
            button_first_y=BUTTON_FIRST_VICTORY_Y,
            image=VICTORY_IMAGE,
            image_width=VICTORY_WIDTH,
            image_y=VICTORY_Y,
            state_1="start",
            state_2="menu",
            state_3="quit",
        )


# Ekran przegranej.
class GameOverScreen(BaseScreen):
    # Ustawia przyciski i grafikę ekranu przegranej.
    def __init__(self):
        super().__init__(
            button_names=["RETRY", "MENU", "QUIT"],
            button_first_y=BUTTON_FIRST_GAME_OVER_Y,
            image=GAME_OVER_IMAGE,
            image_width=GAME_OVER_WIDTH,
            image_y=GAME_OVER_Y,
            state_1="start",
            state_2="menu",
            state_3="quit",
        )
