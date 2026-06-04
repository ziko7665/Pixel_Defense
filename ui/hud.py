# HUD gry. Rysuje panel boczny, życia, wynik, poziom, licznik przeciwników i aktywne buffy.
import pygame
from constants import *


# Panel boczny z informacjami o stanie gry.
class HUD:
    # Ładuje fonty, panel HUD, serca i ikonki aktywnych powerupów.
    def __init__(self):
        self.font = pygame.font.Font(HUD_FONT_PATH, HUD_FONT_SIZE)
        self.score_color = HUD_SCORE_COLOR
        self.level_color = HUD_LEVEL_COLOR
        self.enemies_counter_color = HUD_ENEMIES_COUNTER_COLOR
        self.powerup_images = POWERUP_IMAGES.copy()
        for type in self.powerup_images:
            self.powerup_images[type] = pygame.image.load(
                self.powerup_images[type]
            ).convert_alpha()

        for type in POWERUP_IMAGES:
            self.powerup_images[type] = pygame.transform.scale(
                self.powerup_images[type],
                (POWERUP_ICON_SIZE, POWERUP_ICON_SIZE),
            )
        # <
        self.images = {
            "panel": pygame.image.load(HUD_PANEL_IMAGE).convert_alpha(),
            "heart": pygame.image.load(HUD_HEART_IMAGE).convert_alpha(),
        }
        self.images["heart"] = pygame.transform.scale(
            self.images["heart"], HUD_HEART_SIZE
        )
        panel_rect = pygame.Rect(
            HUD_PANEL_OFFSET_X, HUD_PANEL_OFFSET_Y, HUD_PANEL_RECT_X, HUD_PANEL_RECT_Y
        )
        self.images["panel"] = self.images["panel"].subsurface(panel_rect).copy()
        self.images["panel"] = pygame.transform.scale(
            self.images["panel"], (HUD_PANEL_WIDTH, HUD_PANEL_HEIGHT)
        )
        # >

        hud_width = self.images["panel"].get_width()
        hud_height = self.images["panel"].get_height()

        panel_x = MAP_WIDTH + (HUD_WIDTH - hud_width) // 2
        panel_y = (SCREEN_HEIGHT - hud_height) // 2

        # <
        self.panel_pos = (panel_x, panel_y)
        self.panel_rect = self.images["panel"].get_rect(topleft=(panel_x, panel_y))

        self.panel_rect = self.images["panel"].get_rect(topleft=(panel_x, panel_y))
        # >

        self.offsets = {
            "lives": (22, 45),
            "score": (25, 122),
            "level": (51, 196),
            "enemies": (50, 273),
            "powerups": (20, 334),
        }

    # Przelicza offset elementu HUD na realną pozycję na ekranie.
    def get_pos(self, name):
        offset_x, offset_y = self.offsets[name]
        return self.panel_rect.x + offset_x, self.panel_rect.y + offset_y

    def draw(self, screen, player, enemies, score, level, enemy_pool):

        self.draw_panel(screen)
        self.draw_lives(screen, player.lives)
        self.draw_score(screen, score)
        self.draw_level(screen, level + 1)
        self.draw_enemy_counter(screen, enemies, enemy_pool)
        self.draw_powerups(screen, player)

    # Rysuje tło i grafikę panelu HUD.
    def draw_panel(self, screen):
        pygame.draw.rect(
            screen, HUD_BACKGROUND_COLOR, (MAP_WIDTH, 0, HUD_WIDTH, HUD_HEIGHT)
        )
        screen.blit(self.images["panel"], self.panel_rect)

    # Rysuje serca gracza albo licznik żyć przy większej liczbie.
    def draw_lives(self, screen, lives):

        offset_x, offset_y = self.offsets["lives"]

        x = self.panel_rect.x + offset_x
        y = self.panel_rect.y + offset_y

        if lives <= 3:
            for l in range(lives):
                n = l * HUD_HEART_GAP
                screen.blit(self.images["heart"], (x + n, y))

        else:
            screen.blit(self.images["heart"], (x+ HUD_HEART_GAP//2, y ))

            text = self.font.render(f"x{lives}", False, HUD_LIVES_TEXT_COLOR)
            screen.blit(text, (x + 2 * HUD_HEART_GAP, y + HUD_LIVES_TEXT_Y_OFFSET))

    # Rysuje wynik gracza.
    def draw_score(self, screen, score):
        text = self.font.render(f"{score:06}", False, self.score_color)
        offset_x, offset_y = self.offsets["score"]

        x = self.panel_rect.x + offset_x
        y = self.panel_rect.y + offset_y
        screen.blit(text, (x, y))

    # Rysuje numer aktualnego poziomu.
    def draw_level(self, screen, level):
        text = self.font.render(f"{level:02}", False, self.level_color)
        offset_x, offset_y = self.offsets["level"]

        x = self.panel_rect.x + offset_x
        y = self.panel_rect.y + offset_y
        screen.blit(text, (x, y))

    # Rysuje liczbę przeciwników pozostałych na poziomie.
    def draw_enemy_counter(self, screen, enemies, enemy_pool):

        enemies_num = len(enemy_pool) + len(enemies)
        text = self.font.render(f"{enemies_num:02}", False, self.enemies_counter_color)
        offset_x, offset_y = self.offsets["enemies"]
        x = self.panel_rect.x + offset_x
        y = self.panel_rect.y + offset_y
        screen.blit(text, (x, y))

    # Rysuje ikonki aktualnie aktywnych buffów.
    def draw_powerups(self, screen, player):
        x, y = self.get_pos("powerups")

        active_powerups = []

        if player.shield_active:
            active_powerups.append("shield")

        if player.speed_boost_active:
            active_powerups.append("speed_boost")

        if player.rapid_fire_active:
            active_powerups.append("rapid_fire")

        for i, powerup_name in enumerate(active_powerups):
            icon_x = x + i * (POWERUP_ICON_SIZE + POWERUP_ICON_GAP)
            screen.blit(self.powerup_images[powerup_name], (icon_x, y))
