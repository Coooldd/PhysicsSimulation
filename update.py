from vector2 import Vector2

def UpdateNormally(particles, mousePos):
    for mainParticle in particles:
            netElecFAtPos = Vector2(0, 0)
            # get elec field of all other particles than main particle
            for particle1 in particles:
                if particle1 != mainParticle:
                    netElecFAtPos += particle1.getElecFieldAtPos(mainParticle.pos)  # electrical field of particle 0

            force = netElecFAtPos * mainParticle.charge
            accel = force / mainParticle.mass
            mainParticle.accel = accel

    for particle in particles:
        particle.Update()

def UpdatePaused():
     pass