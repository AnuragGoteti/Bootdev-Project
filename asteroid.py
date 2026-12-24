from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
import pygame
from logger import log_event
import random

class Asteroid(CircleShape):
      def __init__(self, x: float, y: float, radius: float) -> None:
           super().__init__(x, y, radius)
      def draw (self, screen):
          pygame.draw.circle(screen, "white", self.position, self.radius, width = LINE_WIDTH)
      def update(self, dt):
          self.position += (self.velocity * dt)
      def split(self):
          self.kill()
          if ASTEROID_MIN_RADIUS >= self.radius:
             return "this was a small asteroid" 
          else:
              log_event("asteroid_split")
              randomangle =  random.uniform(20, 50)
              a =  self.velocity.rotate(randomangle)
              b = self.velocity.rotate(-randomangle)
              new_radius = self.radius - ASTEROID_MIN_RADIUS
              asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
              asteroid1.velocity = a * 1.2
              new_radius2 = self.radius - new_radius
              asteroid2 = Asteroid(self.position.x, self.position.y, new_radius2)
              asteroid2.velocity = b * 1.2
