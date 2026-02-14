from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import random
import pygame


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS: return
        log_event("asteroid_split")
        degree = random.uniform(20, 50)
        split_asteroid_1_vector = self.velocity.rotate(degree)
        split_asteroid_2_vector = self.velocity.rotate(degree * -1)
        split_asteroid_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid = Asteroid(self.position.x, self.position.y, split_asteroid_radius)
        asteroid.velocity = split_asteroid_1_vector
        asteroid = Asteroid(self.position.x, self.position.y, split_asteroid_radius)
        asteroid.velocity = split_asteroid_2_vector

    def update(self, dt):
        self.position += self.velocity * dt