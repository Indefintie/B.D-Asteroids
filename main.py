import pygame
import sys
from constants import *
from logger import log_state
from logger import log_event
from player import *
from asteroid import *
from asteroidfield import *
from shot import *

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    AsteroidField.containers = (updatable,)
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids,updatable, drawable)
    Shot.containers = (updatable, drawable, shots)
    PlayerC = Player((SCREEN_WIDTH / 2),(SCREEN_HEIGHT / 2))
    Ateroid_Field= AsteroidField()
    clock = pygame.time.Clock()
    dt = 0
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        for item in drawable:
            item.draw(screen)
        updatable.update(dt)
        for item in asteroids:
            if item.collides_with(PlayerC) == False:
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        for item in asteroids:
            for shot in shots:
                if item.collides_with(shot) == False:
                    item.split()
                    shot.kill()
                    log_event("asteroid_shot")
        pygame.display.flip()
        dt= clock.tick (60) / 1000
        
        

if __name__ == "__main__":
    main()
