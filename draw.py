import prtcls
import pygame
from vector2 import Vector2

PROTON = 1
ELECTRON = -1

scaledProton = pygame.transform.scale(prtcls.Particle.protonImage, (50, 50))
scaledElectron = pygame.transform.scale(prtcls.Particle.electronImage, (50, 50))
regularProton = pygame.image.load("pictures/proton.png")
regularElectron = pygame.image.load("pictures/electron.png")

def DrawNormally(screen, particles):
    screen.fill((150, 150, 150))

    for particle in particles:
        particle.draw(screen)


def DrawPaused(screen, particles, mouse_pos, cursor_selected):
    screen.fill((150, 150, 150))

    for particle in particles:
        particle.draw(screen)

    screen.blit(scaledProton, (1400-100, 0))
    screen.blit(scaledElectron, (1400-50, 0))

    # draw cursor
    if not (cursor_selected is None):
        if cursor_selected == PROTON:
            screen.blit(regularProton, (mouse_pos.x-10, mouse_pos.y-10))
        elif cursor_selected == ELECTRON:
            screen.blit(regularElectron, (mouse_pos.x-10, mouse_pos.y-10))