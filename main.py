import pygame
import sys
from segment import Segment
from player import Snake
from fruit import Fruit
from box import Box
from hole import Hole
from wall import Wall
from mine import Mine
from constants import *

#SETTING GLOBAL INITIALS
pygame.init()

screen = pygame.display.set_mode((GRID_SIZE * 40, GRID_SIZE * 40))

pygame.display.set_caption("Snake")

SCREEN_SIZE = GRID_SIZE * 40

title_font = pygame.font.Font('freesansbold.ttf', SCREEN_SIZE // 4)

font = pygame.font.Font('freesansbold.ttf', SCREEN_SIZE // 12)
#SCREEN CENTER COORDINATES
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
    pixels = pygame.sprite.Group()
    fruits = pygame.sprite.Group()
    if BOX_MODE:
        boxes = pygame.sprite.Group()
        holes = pygame.sprite.Group()
    if WALL_MODE or CRUMBLE_MODE:
        walls = pygame.sprite.Group()

    Snake.containers = (updatable, drawable)
    Fruit.containers = (fruits, drawable, pixels)
    if MINE_MODE:
        Mine.containers = (drawable, updatable)
    if BOX_MODE:
        Box.containers = (boxes, drawable, pixels)
        Hole.containers = (holes, drawable, pixels)
    if WALL_MODE or CRUMBLE_MODE:
        Wall.containers = (walls, drawable, pixels)
    Segment.containers = (pixels)

    player = Snake(0,0)

    #SET OF ALL POSSIBLE COORDINATES
    coordinates = set()
    #GENERATE ALL POSSIBLE COORDINATES
    for i in range(0,GRID_SIZE):
        for j in range(0,GRID_SIZE):
            coordinates.add((i,j))

    #MAKE AN OBJECT OF A SPECIFIED TYPE, COLOR, AND OPTIONAL AMOUNT
    def make_objects(Object, color, amount=FRUIT_SPAWN_AMOUNT, size=1):
        for i in range(0,amount):
            import random
            blocked_positions = set()
            
            for pixel in pixels:
                blocked_positions.add((pixel.x, pixel.y))
            #OBJECT CANNOT SPAWN OVERLAPPING AN EXISTING OBJECT
            choices = (list(coordinates.copy() - blocked_positions))

            if not choices:
                return

            choice = random.choice(choices)

            object = Object(choice[0],choice[1],size*40,color)


    if BOX_MODE:
        make_objects(Box, "orange")
        make_objects(Hole, "yellow")
    else:
        make_objects(Fruit,"red")

    clock = pygame.time.Clock()

    while True:
        #GAME LOOP
        screen.fill("black")

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

        for sprite in updatable:
            sprite.update(player)

        for fruit in fruits:
            if fruit.overlaps(player.head):
                player.add_segment()
                fruit.kill()
                
                if PORTAL_MODE:
                    for other in fruits:
                            other.kill()
                            player.head.x, player.head.y = other.x, other.y
                                            
                if CRUMBLE_MODE:
                    for seg in player:
                        if seg is not player.head:
                            wall = Wall(seg.x,seg.y,40,"grey")
                
                if not BOX_MODE:
                    if not fruits:
                        make_objects(Fruit,"red")
                        if WALL_MODE:
                            make_objects(Wall,"grey",WALL_SPAWN_AMOUNT)
                        if MINE_MODE:
                            make_objects(Mine,"red",MINE_SPAWN_AMOUNT,MINE_SIZE)
                    
                    break

        if BOX_MODE:
            for box in boxes:
                if box.overlaps(player.head):
                    box.update(player,pixels)

                    for hole in holes:
                        if box.overlaps(hole):
                            box.kill()
                            hole.kill()
                            fruit = Fruit(hole.x, hole.y, 40, "red")

            if len(list(boxes)) < len(list(holes)):
                make_objects(Box,"orange",1)

            if not holes and not fruits:
                    make_objects(Box, "orange")
                    make_objects(Hole, "yellow")
                    if WALL_MODE:
                        make_objects(Wall,"grey",WALL_SPAWN_AMOUNT)
                    if MINE_MODE:
                        make_objects(Mine,"red",MINE_SPAWN_AMOUNT,MINE_SIZE)
                    
                    break

        if WALL_MODE or CRUMBLE_MODE:
            for wall in walls:
                if wall.overlaps(player.head):
                    sys.exit()

        for sprite in drawable:
            sprite.draw(screen)

        clock.tick(GAME_SPEED)

        pygame.display.flip()

#CALL MAIN
if __name__ == "__main__":
    main()