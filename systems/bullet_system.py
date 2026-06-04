# System pocisków. Aktualizuje ruch i kolizje pocisków z mapą, czołgami i sobą nawzajem.
from constants import *
from utils.collision import collision


# Aktualizuje pociski i sprawdza ich kolizje.
def update_bullets(environment):
    # Aktualizuje pociski i obsługuje ich kolizje z pociskami, ścianami, enemy i bazą.
    for bullet in environment.bullets:
        bullet.update()

        bullet_to_collide = environment.bullets.copy()
        bullet_to_collide.remove(bullet)
        bullet_collision, bullet_collided = collision(bullet_to_collide, bullet)

        if bullet_collision:
            bullet.active = False
            bullet_collided.active = False
            continue

        for tile in environment.map:
            if tile.getting_hit(bullet):
                environment.sound_system.play_sound("hit")
                bullet.active = False
                break

        if not bullet.active:
            continue

        for enemy in environment.enemies:
            enemy.getting_hit([bullet])

        if not environment.base.active:
            environment.sound_system.stop_drive()
            environment.game_state = "game_over"

    environment.enemies = [enemy for enemy in environment.enemies if enemy.active]
    environment.bullets = [bullet for bullet in environment.bullets if bullet.active]
    environment.map = [wall for wall in environment.map if wall.active]
