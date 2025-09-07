import pygame
from vector2 import Vector2


class Particle(object):
    protonPath = "pictures/proton.png"
    electronPath = "pictures/electron.png"

    protonImage = pygame.image.load(protonPath)
    electronImage = pygame.image.load(electronPath)


    def __init__(self, charge, pos, vel=Vector2(), static=False):
        self.charge = charge
        self.pos = pos
        self.vel = vel
        self.accel = Vector2()
        self.mass = 1.6726E-27
        self.static=static

        if charge > 0:
             self.image = Particle.protonImage
        elif charge < 0:
             self.image = Particle.electronImage
        else:
             print("Error, charge must be non-0")

    def draw(self, screen):
             screen.blit(self.image, (self.pos.x-10, self.pos.y-10))
             #pygame.draw.circle(screen, 'red', (self.pos.x, self.pos.y), 5)

    def getElecFieldAtPos(self, pos):
          distance = (pos-self.pos).magnitude()
          distanceConverted = distance * 10E-2
          EMag = (self.charge * 9E9) / (distanceConverted**2)
          EVec = EMag * (pos - self.pos).unitVector()
          return EVec
    
    def Update(self):
         if not self.static:
            self.vel += self.accel
            self.pos += self.vel