import random
import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH
from logger import log_event
from constants import ASTEROID_MIN_RADIUS

class  Asteroid(CircleShape):
        def __init__(self,x,y,radius):
            super().__init__(x,y,radius)
        def draw(self,screen):
            pygame.draw.circle(screen, "white",self.position,self.radius,LINE_WIDTH)
        def update(self,dt,):
            self.position += self.velocity*dt
        def split(self):
            self.kill()
            if self.radius <= ASTEROID_MIN_RADIUS:
                return
            else:
                log_event("asteroid_split")
                random_angle=random.uniform(20,50)
                ast_a=self.velocity.rotate(random_angle)
                ast_b=self.velocity.rotate(-random_angle)
                new_radius=self.radius-ASTEROID_MIN_RADIUS
                aster_a=Asteroid(self.position.x,self.position.y,new_radius)
                aster_b=Asteroid(self.position.x,self.position.y,new_radius)
                aster_a.velocity=ast_a*1.2
                aster_b.velocity=ast_b*1.2


                


