from turtle import update

import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state
from player import Player
from asteroid import Asteroid
from asteroidfield import *
from logger import log_event
from circleshape import *
from shot import *
import sys

def main():
    print(
    f"Starting Asteroids with pygame version: {pygame.version.ver}\nScreen width: 1280\nScreen height: 720"
    )

pygame.init()

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
dt = 0.0
running = True
updatable = pygame.sprite.Group()
drawable = pygame.sprite.Group()
Player.containers = (updatable, drawable)
player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
asteroids = pygame.sprite.Group()
Asteroid.containers = (asteroids, updatable, drawable)
AsteroidField.containers = (updatable)
asteroidf = AsteroidField()
shots = pygame.sprite.Group()
Shot.containers = (shots, updatable, drawable)

while running:
    log_state()
    dt = clock.tick(60) / 1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    updatable.update(dt)
    for object in asteroids:
        if object.collides_with(player) == True:
            log_event("player_hit")
            print("Game over!")
            sys.exit()
    for asteroid in asteroids:
        for shot in shots:
            if shot.collides_with(asteroid):
                log_event("asteroid_shot")
                asteroid.split()
                shot.kill()


    screen.fill("black")
    for sprite in drawable:
        sprite.draw(screen)
    pygame.display.flip()



if __name__ == "__main__":
    main()
