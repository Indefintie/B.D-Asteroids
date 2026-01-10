from circleshape import *
from constants import *
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self,x, y, radius):
        super().__init__(x, y, radius)
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    def update(self, dt):
        self.position += self.velocity * dt 
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            random_angle =random.uniform(20,50)
            AST1V=  self.velocity.rotate(random_angle)
            AST2V=  self.velocity.rotate(-random_angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            newAST1 = Asteroid(*self.position, new_radius)
            newAST2 = Asteroid(*self.position, new_radius)
            newAST1.velocity = AST1V * 1.2
            newAST2.velocity = AST2V * 1.2 