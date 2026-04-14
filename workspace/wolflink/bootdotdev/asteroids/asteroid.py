import pygame
import random
from logger import log_state, log_event
from constants import *
from circleshape import *



class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius < ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            new_trajectory = random.uniform(20, 50)
            first_asteroid_vector = self.velocity.rotate(new_trajectory)
            second_asteroid_vector = self.velocity.rotate(-new_trajectory)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            asteroid_one = Asteroid(self.position[0], self.position[1], new_radius)
            asteroid_two = Asteroid(self.position[0], self.position[1], new_radius)
            asteroid_one.velocity = first_asteroid_vector * 1.2
            asteroid_two.velocity = second_asteroid_vector * 1.2
