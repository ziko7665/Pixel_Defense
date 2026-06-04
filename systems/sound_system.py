import pygame
from constants import *


class SoundSystem:
    def __init__(self):
        self.sounds = {
            "shoot": pygame.mixer.Sound(SHOOT_SOUND),
            "explosion": pygame.mixer.Sound(EXPLOSION_SOUND),
            "powerup": pygame.mixer.Sound(POWERUP_SOUND),
            "hit": pygame.mixer.Sound(HIT_SOUND),
            "button_click": pygame.mixer.Sound(BUTTON_CLICK_SOUND),
            "game_over": pygame.mixer.Sound(GAME_OVER_SOUND),
            "victory": pygame.mixer.Sound(VICTORY_SOUND),
        }

        self.drive_sound = pygame.mixer.Sound(TANK_DRIVE_SOUND)
        self.drive_channel = pygame.mixer.Channel(1)

        self.current_music = None

        for sound in self.sounds.values():
            sound.set_volume(SOUND_VOLUME)

        self.drive_sound.set_volume(DRIVE_VOLUME)

    def play_sound(self, name):
        if name in self.sounds:
            self.sounds[name].play()

    # <
    def play_drive(self):
        if not self.drive_channel.get_busy():
            self.drive_channel.play(self.drive_sound, loops=-1)

    def stop_drive(self):
        if self.drive_channel.get_busy():
            self.drive_channel.stop()

    # >
    def play_music(self, music_path):
        if self.current_music == music_path:
            return

        pygame.mixer.music.stop()
        pygame.mixer.music.load(music_path)
        pygame.mixer.music.set_volume(MUSIC_VOLUME)
        pygame.mixer.music.play(loops=-1)

        self.current_music = music_path

    def stop_music(self):
        pygame.mixer.music.stop()
        self.current_music = None
