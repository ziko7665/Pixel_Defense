# Przyciski używane w menu, pauzie, game over i victory.
import pygame
from constants import *


# Pojedynczy przycisk UI z obrazkiem, hoverem i tekstem.
class Button:
    def __init__(self, text, x, y):
        self.x = x
        self.y = y
        self.text = text
        self.normal_image = pygame.image.load(BUTTON_BLANK).convert_alpha()
        self.hover_image = pygame.image.load(BUTTON_BLANK_HOVER).convert_alpha()
        self.font = pygame.font.Font(BUTTON_FONT, BUTTON_FONT_SIZE)

        self.rect = self.normal_image.get_rect(topleft=(x, y))

    # Domyślne rysowanie obrazka obiektu na ekranie.
    def draw(self, screen):
        mouse_pos = pygame.mouse.get_pos()

        if self.rect.collidepoint(mouse_pos):
            image = self.hover_image
        else:
            image = self.normal_image

        screen.blit(image, self.rect)

        text = self.font.render(self.text, False, BUTTON_TEXT_COLOR)
        text_rect = text.get_rect(center=self.rect.center)

        text_rect.y += BUTTON_TEXT_Y_OFFSET

        highlight = self.font.render(self.text, False, BUTTON_TEXT_HIGHLIGHT_COLOR)
        highlight_rect = text_rect.copy()
        highlight_rect.x -= 1
        highlight_rect.y -= 1

        screen.blit(highlight, highlight_rect)
        screen.blit(text, text_rect)

    # Sprawdza kliknięcie lewym przyciskiem myszy w obszar przycisku.
    def is_clicked(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                if self.rect.collidepoint(event.pos):
                    return True

        return False


# Pomocnicza klasa do tworzenia i obsługi grupy przycisków.
class ButtonScreen:
    # Tworzy przyciski jeden pod drugim.
    def create_buttons(self, button_names, first_y):
        self.buttons = {}

        for i, text in enumerate(button_names):
            x = SCREEN_WIDTH // 2 - BUTTON_WIDTH // 2
            y = first_y + i * (BUTTON_HEIGHT + BUTTON_GAP)
            self.buttons[text.lower()] = Button(text, x, y)

    # Rysuje wszystkie przyciski ekranu.
    def draw_buttons(self, screen):
        for button in self.buttons.values():
            button.draw(screen)

    # Zwraca nazwę klikniętego przycisku albo None.
    def get_clicked_button(self, events):
        for event in events:
            for name, button in self.buttons.items():
                if button.is_clicked(event):
                    return name
        return None
