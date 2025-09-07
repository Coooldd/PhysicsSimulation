import pygame
import prtcls
from vector2 import Vector2
from update import UpdateNormally
from update import UpdatePaused
from draw import DrawNormally
from draw import DrawPaused
from collision import PointOnBox

screen = pygame.display.set_mode((1400, 800))
clock = pygame.time.Clock()
pygame.display.set_caption("2D thing")

cursor_selected = None
mousePos = Vector2()

particles = [
    prtcls.Particle(-1.6E-19, Vector2(300, 200), vel=Vector2(0.2, 0), static=True),
    prtcls.Particle(1.6E-19, Vector2(330, 200), vel=Vector2(-0.2, 0), static=True),
    prtcls.Particle(-1.6E-19, Vector2(315, 350), vel=Vector2(0, 0)),
]

PROTON = 1
ELECTRON = -1

space_pressed = False
gameRunning = True
while gameRunning:
    # input
    mousePos.x, mousePos.y = pygame.mouse.get_pos()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gameRunning = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                space_pressed = not space_pressed
                cursor_selected = None
                pygame.mouse.set_visible(True)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            # check if proton or electron top right is clicked
            if event.button == 1 and space_pressed:
                # if the mouse collides with the buttons in the top right
                if PointOnBox(mousePos, Vector2(1400-100, 0), 50, 50):
                    pygame.mouse.set_visible(False)
                    cursor_selected = PROTON
                elif PointOnBox(mousePos, Vector2(1400-50, 0), 50, 50):
                    pygame.mouse.set_visible(False)
                    cursor_selected = ELECTRON
                # cursor is not placed on the buttons
                else:
                    if cursor_selected is not None:
                        newParticle = prtcls.Particle(cursor_selected * 1.6E-19, Vector2(mousePos.x, mousePos.y))
                        particles.append(newParticle)

    if not space_pressed:
        UpdateNormally(particles, mousePos)
    else:
        UpdatePaused()

    if not space_pressed:
        DrawNormally(screen, particles)
    else:
        DrawPaused(screen, particles, mousePos, cursor_selected)
    
    pygame.display.flip()

pygame.quit()