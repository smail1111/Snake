import pygame
import sys
from segment import Segment
from player import Snake
from constants import *

pygame.init()

screen = pygame.display.set_mode((GRID_SIZE * 40, GRID_SIZE * 40))

pygame.display.set_caption("Snake")

def main():
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    
    Snake.containers = (updatable, drawable)
    player = Snake(0,0)


    clock = pygame.time.Clock()

    while True:
        
        screen.fill("black")

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

        for sprite in updatable:
            sprite.update()

        for sprite in drawable:
            sprite.draw(screen)

        clock.tick(GAME_SPEED)

        pygame.display.flip()


if __name__ == "__main__":
    main()