import pygame
import sys
from player import Player
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state, log_event
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
	

def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Asteroid.containers = (updatable, drawable, asteroids)
    Shot.containers = (shots, updatable, drawable)
    Player.containers = (updatable, drawable)

    player = Player(x = SCREEN_WIDTH / 2,
				 y = SCREEN_HEIGHT / 2)
    
    AsteroidField.containers = (updatable)
    asteroid_field = AsteroidField()
    
    print("Starting Asteroids with pygame version: 2.6.1\nScreen width: " + str(SCREEN_WIDTH) + "\n" + "Screen height: " + str(SCREEN_HEIGHT))
 
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")

        updatable.update(dt)
        for object in drawable:
            object.draw(screen)

        for asteroid in asteroids:
            collided = asteroid.collides_with(player)
            if collided == True:
                log_event("player_hit")
                print("Game over!")
                sys.exit()

            for shot in shots:
                bullseye = shot.collides_with(asteroid)
                if bullseye == True:
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()

        pygame.display.flip()
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()



