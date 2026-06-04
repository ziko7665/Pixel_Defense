# Funkcje pomocnicze do rysowania elementów niezwiązanych z konkretnym obiektem.
import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT


# Rysuje przyciemnienie/nakładkę na cały ekran.
def draw_overlay(screen, color, alpha):
    # Rysuje półprzezroczyste tło na ekranach pauzy, przegranej i zwycięstwa.
    background = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    background.set_alpha(alpha)
    background.fill(color)
    screen.blit(background, (0, 0))
