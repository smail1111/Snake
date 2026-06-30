import pygame
import random
import sys
from segment import Segment
from player import Snake
from fruit import Fruit
from constants import *

#SETTING GLOBAL INITIALS
pygame.init()

screen = pygame.display.set_mode((GRID_SIZE * 40, GRID_SIZE * 40))

pygame.display.set_caption("Snake")

title_font = pygame.font.Font('freesansbold.ttf', SCREEN_SIZE // 4)

font = pygame.font.Font('freesansbold.ttf', SCREEN_SIZE // 12)

x = SCREEN_SIZE / 2
y = SCREEN_SIZE / 2


def main():
    # TITLE SCREEN LOOP
    while True:

        screen.fill("black")

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

        keys = pygame.key.get_pressed()
        if keys[pygame.K_RETURN]:
            run_snake()


        title_text = title_font.render(f'Snake', True, "white")
        textRect1 = title_text.get_rect()
        textRect1.center = (x, y- SCREEN_SIZE//8)

        play_text = font.render(f'Press Enter to Play', True, "white")
        textRect0 = play_text.get_rect()
        textRect0.center = (x, y+ SCREEN_SIZE//16)

        screen.blit(title_text, textRect1)
        screen.blit(play_text, textRect0)


        pygame.display.flip()


def run_snake():
    #SETTING GAME INITIALS
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    fruits = pygame.sprite.Group()

    Snake.containers = (updatable, drawable)
    Fruit.containers = (fruits, drawable)
    Segment.containers = ()
    
    player = Snake(0,0)

    def make_fruit():
        x, y = random.randint(0,GRID_SIZE-1), random.randint(0,GRID_SIZE-1)

        for seg in player:
            if x == seg.x and y == seg.y:
                x, y = random.randint(0,GRID_SIZE-1), random.randint(0,GRID_SIZE-1)

        fruit = Fruit(x,y,40,FRUIT_COLOR)
    
    make_fruit()
    
    clock = pygame.time.Clock()

    while True:
        #GAME LOOP
        screen.fill("black")

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

        for sprite in updatable:
            sprite.update()
        
        for fruit in fruits:
            if fruit.overlaps(player.head):
                player.add_segment()
                fruit.kill()
                make_fruit()
        
        for sprite in drawable:
            sprite.draw(screen)

        clock.tick(GAME_SPEED)

        pygame.display.flip()

#CALL MAIN
if __name__ == "__main__":
    main()