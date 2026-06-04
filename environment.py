# Główna klasa gry. Łączy mapę, gracza, przeciwników, pociski, powerupy i ekrany menu.
import pygame
from constants import *
from map import text_to_map, LEVEL_1, LEVEL_2, LEVEL_3
from ui import HUD, MenuScreen, PauseScreen, GameOverScreen, VictoryScreen
from entities import PlayerTank, Bullet
from utils.collision import collision, is_entity_on_ice, get_outside_direction
from utils.rendering import draw_overlay
from systems import bullet_system, enemy_spawn_system, powerup_system
from systems.sound_system import SoundSystem


# Centralna klasa sterująca całą grą.
class Environment:
    # Przygotowanie okna, ekranów, mapy, list obiektów i wartości startowych.
    def __init__(self):
        # <
        self.screen = pygame.display.set_mode(
            (SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SCALED | pygame.FULLSCREEN
        )
        # >

        self.clock = pygame.time.Clock()
        self.running = True
        self.levels = [LEVEL_1, LEVEL_2, LEVEL_3]
        self.current_level_num = 0
        self.current_level = self.levels[self.current_level_num]
        self.game_state = "menu"

        self.hud_font = pygame.font.Font(HUD_FONT_PATH, HUD_FONT_SIZE)
        self.map_background = pygame.image.load(MAP_BACKGROUND_IMAGE).convert_alpha()

        self.hud = HUD()
        self.menu_screen = MenuScreen()
        self.pause_screen = PauseScreen()
        self.game_over_screen = GameOverScreen()
        self.victory_screen = VictoryScreen()
        self.sound_system = SoundSystem()

        self.animations = []

        self.explosion_frames = [
            pygame.image.load(path).convert_alpha() for path in EXPLOSION_FRAMES
        ]

        self.shoot_frames = [
            pygame.image.load(path).convert_alpha() for path in SHOOT_FRAMES
        ]

        # <
        self.bomb_frames = [
            pygame.transform.scale(
                pygame.image.load(path).convert_alpha(), BOMB_ANIMATION_SIZE
            )
            for path in BOMB_FRAMES
        ]
        # >

        self.map, self.base, self.player_spawn, self.enemy_spawns = text_to_map(
            self.current_level
        )

        self.player = None
        self.score = 0
        self.powerups = []
        self.next_powerup_score = POWERUP_SCORE_STEP

        self.enemies = []
        self.enemy_pool = []
        self.max_enemies = None
        self.enemy_spawn_cooldown = None
        self.last_enemy_spawn = 0

        self.bullets = []

    # =================================================================PĘTLA=GRY=========================================================================

    # Główna pętla gry. W każdej klatce obsługuje aktualny stan gry.
    def run(self):

        while self.running:
            events = pygame.event.get()
            current_time = pygame.time.get_ticks()

            if self.game_state == "menu":
                self.handle_menu_state(events)

            elif self.game_state == "pause":
                self.handle_pause_state(events)

            elif self.game_state == "playing":
                self.handle_playing_state(events, current_time)

            elif self.game_state == "game_over":
                self.handle_game_over_state(events)

            elif self.game_state == "victory":
                self.handle_victory_state(events)

            self.clock.tick(FPS)
            pygame.display.flip()

        pygame.quit()

    # ====================================================================OBSŁUGA=STANÓW=GRY=========================================================================

    # Stan normalnej rozgrywki: eventy, update, rysowanie i sprawdzenie końca poziomu.
    def handle_playing_state(self, events, current_time):
        self.events(events)
        self.update(current_time)
        self.draw()
        self.check_level_completed()

    # --------------------------------------------------------------OBSŁUGA-STANU-VICTORY------------------------------------------------------------------------------------

    # Obsługa ekranu zwycięstwa.
    def handle_victory_state(self, events):

        action = self.victory_screen.handle_events(events)

        self.handle_game_state(action)

        self.draw()

        draw_overlay(self.screen, GAME_OVER_BACKGROUND_COLOR, GAME_OVER_TRANSPARENCY)

        self.victory_screen.draw(self.screen)

    # --------------------------------------------------------------OBSŁUGA-STANU-GAME-OVER------------------------------------------------------------------------------------

    # Obsługa ekranu przegranej.
    def handle_game_over_state(self, events):

        action = self.game_over_screen.handle_events(events)

        self.handle_game_state(action)

        self.draw()

        draw_overlay(self.screen, GAME_OVER_BACKGROUND_COLOR, GAME_OVER_TRANSPARENCY)

        self.game_over_screen.draw(self.screen)

    # --------------------------------------------------------------OBSŁUGA-STANU-MENU------------------------------------------------------------------------------------

    # Obsługa menu głównego.
    def handle_menu_state(self, events):
        self.sound_system.play_music(MENU_MUSIC)
        action = self.menu_screen.handle_events(events)

        self.handle_game_state(action)

        self.menu_screen.draw(self.screen)

    # --------------------------------------------------------------OBSŁUGA-STANU-PAUSE------------------------------------------------------------------------------------

    # Obsługa pauzy i rysowanie zatrzymanej gry pod przyciemnieniem.
    def handle_pause_state(self, events):
        action = self.pause_screen.handle_events(events)
        self.handle_game_state(action)

        self.draw()

        draw_overlay(self.screen, PAUSE_BACKGROUND_COLOR, PAUSE_TRANSPARENCY)

        self.pause_screen.draw(self.screen)

    # --------------------------------------------------------------NARZEDZIA-DO-OBSŁUGI-GRY------------------------------------------------------------------------------------

    # Sprawdza, czy poziom został wyczyszczony z przeciwników.
    def check_level_completed(self):
        if len(self.enemy_pool) <= 0 and len(self.enemies) <= 0:
            if self.current_level_num < len(self.levels) - 1:
                self.current_level_num += 1
                self.powerups = []
                self.load_level()
            else:
                self.game_state = "victory"
                self.sound_system.stop_drive()
                self.sound_system.play_sound("victory")

    # Resetuje przebieg gry i startuje od pierwszego poziomu.
    def start_new_game(self):

        self.current_level_num = 0
        self.current_level = self.levels[self.current_level_num]

        self.score = 0
        self.powerups = []
        self.next_powerup_score = POWERUP_SCORE_STEP

        self.enemies = []
        self.enemy_pool = []
        self.bullets = []

        self.last_enemy_spawn = 0

        self.load_level()

        self.sound_system.play_music(GAME_MUSIC)
        self.game_state = "playing"

    # Zamienia akcję zwróconą przez ekran UI na zmianę stanu gry.
    def handle_game_state(self, action):
        if action is not None:
            self.sound_system.play_sound("button_click")
        if action == "start":
            self.start_new_game()
        elif action == "resume":
            self.game_state = "playing"
        elif action == "menu":
            self.game_state = "menu"
        elif action == "quit":
            self.running = False

    # =============================================================OBSŁUGIWANIE=EVENTÓW=========================================================================

    # Obsługuje klawiaturę gracza, strzelanie, pauzę i zamknięcie gry.
    def events(self, events):
        for event in events:
            if event.type == pygame.QUIT:
                self.running = False
            # <
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    current_time = pygame.time.get_ticks()
                    if (
                        current_time - self.player.t_last_shoot
                        >= self.player.shoot_cooldown
                    ):
                        bullet_x, bullet_y = self.player.bullet_start_position()

                        self.bullets.append(
                            Bullet(bullet_x, bullet_y, self.player.direction, "player")
                        )
                        self.sound_system.play_sound("shoot")
                        self.start_animation(
                            self.shoot_frames, bullet_x - 8, bullet_y - 8
                        )
                        self.player.t_last_shoot = current_time
                # >

                if event.key == pygame.K_a:
                    self.player.add_pressed_direction("LEFT")
                elif event.key == pygame.K_d:
                    self.player.add_pressed_direction("RIGHT")
                elif event.key == pygame.K_w:
                    self.player.add_pressed_direction("UP")
                elif event.key == pygame.K_s:
                    self.player.add_pressed_direction("DOWN")

                if event.key == pygame.K_ESCAPE:
                    self.sound_system.stop_drive()
                    self.game_state = "pause"

            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_a:
                    self.player.remove_pressed_direction("LEFT")
                elif event.key == pygame.K_d:
                    self.player.remove_pressed_direction("RIGHT")
                elif event.key == pygame.K_w:
                    self.player.remove_pressed_direction("UP")
                elif event.key == pygame.K_s:
                    self.player.remove_pressed_direction("DOWN")

    # ===============================================================UPDATE=I=KOLIZJE=======================================================================

    # Aktualizuje wszystkie systemy aktywne podczas normalnej rozgrywki.
    def update(self, current_time):
        # aktualizowanie wszystkiego

        self.update_player(current_time)
        self.update_enemies(current_time)
        bullet_system.update_bullets(self)
        enemy_spawn_system.spawn_enemy_if_possible(self, current_time)

        powerup_system.spawn_powerup_by_score(self)
        powerup_system.update_powerups(self, current_time)
        powerup_system.update_powerups_effects(self, current_time)
        self.update_animations(current_time)

    # -----------------------------------------------------------------UPDATE-GRACZA------------------------------------------------------------------------------------

    # Aktualizuje gracza, kolizje gracza, lód oraz przegraną po utracie życia lub bazy.
    def update_player(self, current_time):

        old_p_x = self.player.x
        old_p_y = self.player.y

        moving = self.player.update()

        if moving or self.player.sliding:
            self.sound_system.play_drive()
        else:
            self.sound_system.stop_drive()

        on_ice = is_entity_on_ice(self.map, self.player)
        self.player.update_slide(on_ice, moving, current_time)

        wall_collision, tile = collision(self.map, self.player)
        enemy_collision, _ = collision(self.enemies, self.player)

        if enemy_collision or (wall_collision and tile.blocks_t):

            self.player.x = old_p_x
            self.player.y = old_p_y

            self.player.rect.x = self.player.x + TANK_COLLISION_MARGIN
            self.player.rect.y = self.player.y + TANK_COLLISION_MARGIN

            self.player.sliding = False

        if self.player.lives <= 0:
            self.player.active = False
            self.game_state = "game_over"

            self.sound_system.stop_drive()
            self.sound_system.play_sound("game_over")

        if self.player.getting_hit(self.bullets):
            if self.player.hp <= 0:
                self.player.lives -= 1
                self.player.x, self.player.y = self.player_spawn
                self.player.rect.x = self.player.x + TANK_COLLISION_MARGIN
                self.player.rect.y = self.player.y + TANK_COLLISION_MARGIN
                self.player.hp = PLAYER_HP

    # --------------------------------------------------------------UPDATE-PRZECIWNIKÓW------------------------------------------------------------------------------------

    # Aktualizuje przeciwników, ich AI, kolizje, strzały i śmierć.
    def update_enemies(self, current_time):

        for enemy in self.enemies:

            old_e_x = enemy.x
            old_e_y = enemy.y

            if enemy.escape_mode:
                enemy.escape(current_time)

            else:
                if current_time - enemy.last_ai_update >= AI_UPDATE_COOLDOWN:
                    if enemy.target_type == "player":
                        enemy.direction = enemy.get_direction_to_target(
                            self.player.x, self.player.y, current_time
                        )

                    elif enemy.target_type == "base":
                        enemy.direction = enemy.get_direction_to_target(
                            self.base.x, self.base.y, current_time
                        )

                    enemy.last_ai_update = current_time

            enemy.update()

            wall_collision, tile = collision(self.map, enemy)

            enemies_to_coollide = self.enemies.copy()
            enemies_to_coollide.remove(enemy)
            enemy_collision, _ = collision(enemies_to_coollide, enemy)

            player_collision, _ = collision([self.player], enemy)

            outside_direction = get_outside_direction(enemy)
            outside_map = outside_direction is not None

            if (
                (wall_collision and tile.blocks_t)
                or enemy_collision
                or player_collision
                or outside_map
            ):
                enemy.x = old_e_x
                enemy.y = old_e_y

                enemy.x = max(0, min(enemy.x, MAP_WIDTH - enemy.size))
                enemy.y = max(0, min(enemy.y, MAP_HEIGHT - enemy.size))

                enemy.rect.x = enemy.x + TANK_COLLISION_MARGIN
                enemy.rect.y = enemy.y + TANK_COLLISION_MARGIN

                if outside_map or (wall_collision and tile.blocks_t) or enemy_collision:

                    if outside_map:
                        enemy.blocked_direction = outside_direction
                    else:
                        enemy.blocked_direction = enemy.direction

                    enemy.blocked_until = current_time + ENEMY_BLOCKED_DIRECTION_TIME

                    if not enemy.escape_mode:
                        enemy.escape_mode = True
                        enemy.escape_start_time = current_time
                        enemy.escape_start_x = enemy.x
                        enemy.escape_start_y = enemy.y

                    enemy.change_direction_avoiding_blocked(current_time)
                    enemy.last_ai_update = current_time

            if enemy.shooting(current_time):
                bullet_x, bullet_y = enemy.bullet_start_position()
                bullet = Bullet(bullet_x, bullet_y, enemy.direction, "enemy")
                self.bullets.append(bullet)

            if enemy.hp <= 0:
                self.score += enemy.points
                self.sound_system.play_sound("explosion")
                self.start_animation(self.explosion_frames, enemy.x, enemy.y)
                enemy.active = False

        # <
        self.bullets = [bullet for bullet in self.bullets if bullet.active]
        self.enemies = [enemy for enemy in self.enemies if enemy.active]
        # >

    # ===================================================================RYSOWANIE=================================================================================

    # Rysuje całą scenę gry w odpowiedniej kolejności warstw.
    def draw(self):

        self.screen.blit(self.map_background, (0, 0))
        # podłoże
        for tile in self.map:
            if tile.layer == LAYER_FLOOR:
                tile.draw(self.screen)

        # ściany, woda, baza
        for tile in self.map:
            if tile.layer == LAYER_WALLS:
                tile.draw(self.screen)
        # powerupy
        for powerup in self.powerups:
            powerup.draw(self.screen)

        # czołgi
        for enemy in self.enemies:
            enemy.draw(self.screen)

        self.player.draw(self.screen)

        # pociski
        for bullet in self.bullets:
            bullet.draw(self.screen)

        # krzaki
        for tile in self.map:
            if tile.layer == LAYER_TOP:
                tile.draw(self.screen)

        for animation in self.animations:
            frame = animation["frames"][animation["frame_index"]]
            self.screen.blit(frame, (animation["x"], animation["y"]))

        # HUD
        self.draw_hud()

    # -----------------------------------------------------------------RYSOWANIE-HUD------------------------------------------------------------------------------------

    # Rysuje boczny panel HUD.
    def draw_hud(self):

        self.hud.draw(
            self.screen,
            self.player,
            self.enemies,
            self.score,
            self.current_level_num,
            self.enemy_pool,
        )

    # =================================================================ŁADOWANIE=MAPY=========================================================================

    # Ładuje aktualny poziom, resetuje mapę, spawny, gracza i parametry enemy.
    def load_level(self):
        # ładowanie mapy

        self.current_level = self.levels[self.current_level_num]

        (
            self.map,
            self.base,
            self.player_spawn,
            self.enemy_spawns,
        ) = text_to_map(self.current_level)

        self.enemy_pool = self.current_level["enemy_pool"].copy()
        self.max_enemies = self.current_level["max_enemies"]
        self.enemy_spawn_cooldown = self.current_level["enemy_spawn_cooldown"]
        self.last_enemy_spawn = 0

        self.bullets = [bullet for bullet in self.bullets if bullet.active]
        x, y = self.player_spawn
        self.player = PlayerTank(x, y)

        self.bullets = []

    # ==============================================================================ANIMACJE=================================================================================

    # <
    def start_animation(self, frames, x, y):
        self.animations.append(
            {
                "frames": frames,
                "x": x,
                "y": y,
                "frame_index": 0,
                "last_frame_time": pygame.time.get_ticks(),
                "active": True,
            }
        )

    def update_animations(self, current_time):
        for animation in self.animations:
            if current_time - animation["last_frame_time"] >= ANIMATION_FRAME_TIME:
                animation["frame_index"] += 1
                animation["last_frame_time"] = current_time

                if animation["frame_index"] >= len(animation["frames"]):
                    animation["active"] = False

        self.animations = [
            animation for animation in self.animations if animation["active"]
        ]


# >
