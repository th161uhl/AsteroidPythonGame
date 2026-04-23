import pygame
import sys
from constants import *
from logger import log_state
import player
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from logger import log_event
from circleshape import CircleShape
from shot import Shot


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    clock = pygame.time.Clock()
    #time that has passed between the last time .tick() has been called in seconds
    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # setting static containers
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, drawable, updatable)

    asteroidField = AsteroidField()
    spieler = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

    #start of the gameloop
    while(True):
        log_state()
        dt = clock.tick(60)

        #convertion to milliseconds
        dt = dt/1000
        #print(dt)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            pass
        
        #spieler.update(dt)
        screen.fill("black")

        for player in updatable:
            player.update(dt)
            for player in drawable:
                player.draw(screen)

        for asteroid in asteroids:
            if spieler.collides_with(asteroid) == True:
                log_event("player_hit")
                print("Game Over !")
                sys.exit()
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()
                    

        #spieler.draw(screen)
        pygame.display.flip()
        



if __name__ == "__main__":
    main()
