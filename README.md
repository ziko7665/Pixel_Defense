# Pixel Defense

Pixel Defense is a 2D arcade tank game made in Python with Pygame. The project was inspired by classic retro tank games such as Tanks 1990 and was created as a laboratory project for the course **Programming in High-Level Languages**.

The main goal of the game is to defend the base, destroy enemy tanks and complete all available levels. The game includes a tile-based map, different enemy types, shooting mechanics, power-ups, simple enemy AI, sound effects, music, menus and a HUD.

## Features

- Player-controlled tank with movement and shooting
- Three playable levels with different map layouts
- Several enemy tank types with different speed, health and shooting cooldowns
- Enemy spawning system with level-based enemy pools
- Destructible brick walls and indestructible steel walls
- Terrain elements such as water, bushes and ice
- Power-ups: shield, speed boost, rapid fire, extra life and bomb
- Collision system for tanks, bullets, walls, enemies and the base
- Score counter, lives display and level information in the HUD
- Main menu, pause screen, game over screen and victory screen
- Sound effects, background music and simple animations

## Technologies

- Python
- Pygame
- Object-oriented programming
- Tile-based map system
- Modular project structure

## How to run

First clone the repository:

```bash
git clone git@github.com:ziko7665/Pixel_Defense.git
cd Pixel_Defense
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install Pygame:

```bash
pip install pygame
```

Run the game:

```bash
python main.py
```

## Controls

| Key | Action |
| --- | --- |
| W | Move up |
| A | Move left |
| S | Move down |
| D | Move right |
| Space | Shoot |
| Esc | Pause |
| Mouse | Menu buttons |

## Gameplay overview

The player controls a tank and has to defend the base marked on the map. Enemy tanks spawn from predefined spawn points and try to attack the player or the base. The player loses if all lives are gone or if the base is destroyed.

Destroying enemies gives points. After reaching score thresholds, power-ups can appear on the map. Some of them work for a limited time, while others give an instant effect.

## Project structure

```text
Pixel_Defense/
├── assets/              # Images, fonts, music and sounds
├── entities/            # Player, enemies, bullets, tanks and power-ups
├── map/                 # Level definitions, tiles and map loading
├── systems/             # Bullet, enemy spawn, power-up and sound systems
├── ui/                  # HUD, buttons, menu and game screens
├── utils/               # Collision and rendering helpers
├── constants.py         # Game settings and asset paths
├── environment.py       # Main game environment and game loop logic
└── main.py              # Entry point
```

## Main code modules

### `main.py`
Starts Pygame, creates the game environment and runs the main loop.

### `environment.py`
Connects the whole game together. It manages the current game state, updates the player and enemies, handles collisions, loads levels, draws the scene and switches between menu, gameplay, pause, game over and victory screens.

### `entities/`
Contains the main game objects, including the player tank, enemy tanks, bullets and power-ups.

### `map/`
Contains the level layouts and tile classes. The map is built from text-based level definitions, where symbols represent walls, water, bushes, ice, base, player spawn and enemy spawn points.

### `systems/`
Contains separate systems for bullets, enemy spawning, power-ups and sounds. This keeps the main game class cleaner and easier to understand.

### `ui/`
Contains the HUD, buttons and screens used in the game.

## Assets

The project uses external graphic and font assets. Asset license information is stored in the `assets/licenses/` directory. Some tile assets come from Kenney and are released under CC0.

## Project context

This project was made for university laboratory classes. The main focus was to practice Python, Pygame, object-oriented programming, code organization and building a complete playable project with multiple game systems.
