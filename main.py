from player import Player
from logger import log_state
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_TURN_SPEED
from asteroid import Asteroid
from logger import log_event
import pygame
import sys
from shot import Shot
from asteriodfield import AsteroidField
def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0.0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers =  (updatable)
    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)
    feild = AsteroidField()
    p1 = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
               return
        screen.fill("black")
        updatable.update(dt)
        for eachone in asteroids:
            if eachone.collides_with(p1) == True:
               log_event("player_hit")
               print("Game Over!")
               sys.exit()
        for eachone in asteroids:
            for eachshot in shots:
                if eachone.collides_with(eachshot) == True:
                   log_event("asteroid_shot")
                   eachone.split()
                   eachshot.kill()
        for item in drawable:
            item.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60)/1000
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
