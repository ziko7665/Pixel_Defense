# Stałe projektu. Tutaj są zebrane rozmiary, ścieżki do assetów i parametry balansu gry.
FPS = 60
TILE_SIZE = 32

# ===================================================================================MAPA=I=ŚCIANY====================================================================================

MAP_ROWS = 12
MAP_COLUMNS = 16
MAP_BACKGROUND_IMAGE = "assets/images/backgrounds/map_background.png"
MAP_WIDTH = MAP_COLUMNS * TILE_SIZE
MAP_HEIGHT = MAP_ROWS * TILE_SIZE
LAYER_FLOOR = 0
LAYER_WALLS = 1
LAYER_TOP = 3

WALL_PART_SIZE = 16
WALL_SIZE = TILE_SIZE
WALL_HP = 4
STEEL_WALL_IMAGE = "assets/images/tiles/steel_wall.png"
BRICK_WALL_IMAGE = "assets/images/tiles/brick_wall.png"
WATER_IMAGE = "assets/images/tiles/water.png"
BUSH_IMAGE = "assets/images/tiles/bush.png"
BASE_IMAGE = "assets/images/tiles/base.png"
ICE_IMAGE = "assets/images/tiles/ice.png"
ICE_SLIDE_DURATION = 300

# ===================================================================================HUD========================================================================================

HUD_WIDTH = 144
HUD_HEIGHT = MAP_HEIGHT

HUD_SCORE_COLOR = (185, 198, 93)
HUD_LEVEL_COLOR = (58, 159, 120)
HUD_BACKGROUND_COLOR = (14, 20, 25)
HUD_ENEMIES_COUNTER_COLOR = (131, 22, 60)

HUD_PANEL_WIDTH = 128
HUD_PANEL_HEIGHT = 376
HUD_PANEL_OFFSET_X = 70
HUD_PANEL_OFFSET_Y = 10
HUD_PANEL_RECT_X = 118
HUD_PANEL_RECT_Y = 367
HUD_PANEL_IMAGE = "assets/images/ui/hud_panel.png"

HUD_FONT_SIZE = 24
HUD_FONT_PATH = "assets/fonts/arcade_classic.ttf"
HUD_LIVES_TEXT_Y_OFFSET = 4
HUD_HEART_IMAGE = "assets/images/ui/heart.png"
HUD_HEART_SIZE = (TILE_SIZE, TILE_SIZE)
HUD_HEART_GAP = 25
HUD_LIVES_TEXT_COLOR = (190, 210, 160)

BUTTON_BLANK = "assets/images/ui/button.png"
BUTTON_BLANK_HOVER = "assets/images/ui/button_hover.png"
BUTTON_WIDTH = 192
BUTTON_HEIGHT = 40
BUTTON_SIZE = (BUTTON_WIDTH, BUTTON_HEIGHT)
BUTTON_GAP = 16
BUTTON_TEXT_COLOR = (25, 35, 45)
BUTTON_TEXT_HIGHLIGHT_COLOR = (105, 120, 130)
BUTTON_TEXT_Y_OFFSET = -1
BUTTON_FONT = "assets/fonts/upheaval.ttf"
BUTTON_FONT_SIZE = 24

BUTTON_FIRST_PAUSE_Y = 175
BUTTON_FIRST_VICTORY_Y = 220
BUTTON_FIRST_GAME_OVER_Y = 175

MENU_BACKGROUND = "assets/images/backgrounds/menu_background.png"

PAUSE_IMAGE = "assets/images/screens/pause_logo.png"
PAUSE_WIDTH = 400
PAUSE_Y = 10

PAUSE_BACKGROUND_COLOR = (0, 0, 0)
PAUSE_TRANSPARENCY = 180

VICTORY_IMAGE = "assets/images/screens/victory.png"
VICTORY_WIDTH = 300
VICTORY_Y = 5

GAME_OVER_IMAGE = "assets/images/screens/game_over.png"
GAME_OVER_WIDTH = 300
GAME_OVER_HEIGHT = 151
GAME_OVER_BACKGROUND_COLOR = (65, 12, 25)
GAME_OVER_TRANSPARENCY = 180
GAME_OVER_Y = 15

# ===================================================================================EKRAN========================================================================================


SCREEN_WIDTH = MAP_WIDTH + HUD_WIDTH
SCREEN_HEIGHT = MAP_HEIGHT

# ===================================================================================CZOŁG========================================================================================

TANK_SIZE = TILE_SIZE
TANK_SPAWN_TYPES = ["1", "2", "3", "4"]
TANK_COLLISION_MARGIN = 1

# ===================================================================================GRACZ========================================================================================

PLAYER_SPEED = 1
PLAYER_IMAGE = "assets/images/tanks/player_tank.png"
PLAYER_HP = 1
PLAYER_LIVES = 3
PLAYER_COOLDOWN = 500

# =================================================================================PRZECIWNICY========================================================================================

ENEMY_BLOCKED_DIRECTION_TIME = 1000
AI_UPDATE_COOLDOWN = 300
ENEMY_ESCAPE_DURATION = 700
ENEMY_TURN_TOLERANCE = 4
ENEMY_UPGRADE_STATS = {
    1: {
        "hp_mult": 1.0,
        "speed_mult": 1.0,
        "cooldown_mult": 1.0,
        "points_mult": 1.0,
    },
    2: {
        "hp_mult": 1.5,
        "speed_mult": 1.0,
        "cooldown_mult": 0.85,
        "points_mult": 1.5,
    },
    3: {
        "hp_mult": 2.0,
        "speed_mult": 1.15,
        "cooldown_mult": 0.7,
        "points_mult": 2.0,
    },
}

BASIC_TANK_SPEED = 1
BASIC_TANK_COOLDOWN = 1500
BASIC_TANK_HP = 1
BASIC_TANK_IMAGE = "assets/images/tanks/enemy_basic.png"
BASIC_TANK_POINTS = 50

FAST_TANK_SPEED = 1.5
FAST_TANK_COOLDOWN = 1400
FAST_TANK_HP = 1
FAST_TANK_IMAGE = "assets/images/tanks/enemy_fast.png"
FAST_TANK_POINTS = 100

ARMORED_TANK_SPEED = 0.5
ARMORED_TANK_COOLDOWN = 2500
ARMORED_TANK_HP = 2
ARMORED_TANK_IMAGE = "assets/images/tanks/enemy_armored.png"
ARMORED_TANK_POINTS = 150

SHOOTER_TANK_SPEED = 1
SHOOTER_TANK_COOLDOWN = 500
SHOOTER_TANK_HP = 1
SHOOTER_TANK_IMAGE = "assets/images/tanks/enemy_shooter.png"
SHOOTER_TANK_POINTS = 200

# ===================================================================================POCISK========================================================================================

BULLET_SIZE = 16
BULLET_SPEED = 8
BULLET_IMAGE = "assets/images/bullets/bullet.png"


POWERUP_SCORE_STEP = 400
POWERUP_TYPES = ["shield", "speed_boost", "rapid_fire", "extra_life", "bomb"]
POWERUP_SIZE = TILE_SIZE
POWERUP_ICON_SIZE = 24
POWERUP_ICON_GAP = 6
SHIELD_DURATION = 5000
SPEED_BOOST_DURATION = 5000
SPEED_BOOST_VALUE = 2
RAPID_FIRE_COOLDOWN = 150
RAPID_FIRE_DURATION = 5000

POWERUP_SPAWN_CHANCES = {
    "shield": 30,
    "speed_boost": 25,
    "rapid_fire": 25,
    "extra_life": 10,
    "bomb": 10,
}
POWERUP_IMAGES = {
    "shield": "assets/images/powerups/shield.png",
    "speed_boost": "assets/images/powerups/speed_boost.png",
    "rapid_fire": "assets/images/powerups/rapid_fire.png",
    "extra_life": "assets/images/powerups/extra_life.png",
    "bomb": "assets/images/powerups/bomb.png",
}

# ===================================================================================DŹWIĘK========================================================================================

SHOOT_SOUND = "assets/sounds/shoot.wav"
EXPLOSION_SOUND = "assets/sounds/explosion.wav"
POWERUP_SOUND = "assets/sounds/powerup.wav"
HIT_SOUND = "assets/sounds/hit.wav"
BUTTON_CLICK_SOUND = "assets/sounds/button_click.wav"
GAME_OVER_SOUND = "assets/sounds/game_over.wav"
VICTORY_SOUND = "assets/sounds/victory.wav"
TANK_DRIVE_SOUND = "assets/sounds/tank_drive_loop.wav"

MENU_MUSIC = "assets/music/menu_music.mp3"
GAME_MUSIC = "assets/music/game_music.mp3"

SOUND_VOLUME = 0.45
DRIVE_VOLUME = 0.25
MUSIC_VOLUME = 0.25

# ==================================================================================ANIMACJE====================================================================================

EXPLOSION_FRAMES = [
    "assets/images/animations/tank_explosion/tank_explosion1.png",
    "assets/images/animations/tank_explosion/tank_explosion2.png",
    "assets/images/animations/tank_explosion/tank_explosion3.png",
    "assets/images/animations/tank_explosion/tank_explosion4.png",
    "assets/images/animations/tank_explosion/tank_explosion5.png",
    "assets/images/animations/tank_explosion/tank_explosion6.png",
]

SHOOT_FRAMES = [
    "assets/images/animations/shoot/shoot1.png",
    "assets/images/animations/shoot/shoot2.png",
    "assets/images/animations/shoot/shoot3.png",
]
BOMB_FRAMES = [
    "assets/images/animations/bomb_explosion/bomb_explosion1.png",
    "assets/images/animations/bomb_explosion/bomb_explosion2.png",
    "assets/images/animations/bomb_explosion/bomb_explosion3.png",
    "assets/images/animations/bomb_explosion/bomb_explosion4.png",
]

BOMB_ANIMATION_SIZE = (512, 384)
ANIMATION_FRAME_TIME = 70

# ====================================================================================INNE=====================================================================================


ANGLES = {"UP": 90, "DOWN": -90, "LEFT": 0, "RIGHT": 0}
DIRECTIONS = ["UP", "DOWN", "LEFT", "RIGHT"]
