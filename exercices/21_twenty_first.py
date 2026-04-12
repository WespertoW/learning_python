import pygame
import time

pygame.mixer.init()

pygame.mixer.music.load(r"E:\Videos\Musicas\Musica De fundo p video engraçado.mp3")

pygame.mixer.music.set_volume(0.5)

pygame.mixer.music.play()

print("Tocando musica aperta Crtl + C para parar e limpar a lista.")

try:
    while pygame.mixer.music.get_busy():
        time.sleep(1)
except KeyboardInterrupt:
    pygame.mixer.music.stop()
    print("\nMusica interrompida e limpando a lista")