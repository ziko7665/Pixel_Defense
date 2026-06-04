# Plik startowy. Tworzy obiekt gry i uruchamia główną pętlę.
import pygame
from environment import Environment

pygame.init()
pygame.mixer.init()


game = Environment()

game.run()


# Kod napisany przez sztuczną inteligencję jest oznaczony pomiedzy komentarzami #< i #>.
# Wszystko, co znajduje się pomiędzy tymi komentarzami, zostało wygenerowane przez AI.
# Większośc komentarzy do funkcji, klas i zmiennych została również wygenerowana przez AI.
# Wygenerowany kod stanowi ok. 9% całości projektu.
# Kod poza tym został napisany ręcznie.
