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

def render_text(text,color,size,position):
    text = pygame.font.Font("freesansbold.ttf", size).render(text, True, color)
    rect = text.get_rect()
    rect.center = position
    return text, rect

#SCREEN CENTER COORDINATES
x = SCREEN_SIZE // 2
y = SCREEN_SIZE // 2

configs = {
            "box": False, 
            "wall": False, 
            "crumble": False, 
            "portal": False, 
            "mine": False, 
            "loop": False
            }

def main():
    # TITLE SCREEN LOOP
    while True:

        screen.fill("black")

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

        keys = pygame.key.get_pressed()
        if keys[pygame.K_RETURN]:
            run_snake(configs)
        
        elif keys[pygame.K_1]:
            configs["box"] = True
        elif keys[pygame.K_2]:
            configs["wall"] = True
        elif keys[pygame.K_3]:
            configs["crumble"] = True
        elif keys[pygame.K_4]:
            configs["portal"] = True
        elif keys[pygame.K_5]:
            configs["mine"] = True
        elif keys[pygame.K_6]:
            configs["loop"] = True

        title_text, text_rect_3 = render_text(
            f"Snake", "white", SCREEN_SIZE // 4, (x, y - SCREEN_SIZE // 10))

        play_text, text_rect_2 = render_text(
            f"Press Enter to Play", "white", SCREEN_SIZE // 12, (x, y + SCREEN_SIZE // 10))
        
        settings_text, text_rect_1 = render_text(
            f"{str(configs).upper()[1:-1]}", "white", SCREEN_SIZE // 50 , (x, y + SCREEN_SIZE // 3))

        screen.blit(title_text, text_rect_3)
        screen.blit(play_text, text_rect_2)
        screen.blit(settings_text, text_rect_1)


        pygame.display.flip()


def run_snake(configs):
    #SETTING GAME INITIALS
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    pixels = pygame.sprite.Group()
    fruits = pygame.sprite.Group()
    if configs["box"]:
        boxes = pygame.sprite.Group()
        holes = pygame.sprite.Group()
    if configs["wall"] or configs["crumble"]:
        walls = pygame.sprite.Group()

    Snake.containers = (updatable, drawable)
    Fruit.containers = (fruits, drawable, pixels)
    if configs["mine"]:
        Mine.containers = (drawable, updatable)
    if configs["box"]:
        Box.containers = (boxes, drawable, pixels)
        Hole.containers = (holes, drawable, pixels)
    if configs["wall"] or configs["crumble"]:
        Wall.containers = (walls, drawable, pixels)
    Segment.containers = (pixels)

    player = Snake(0, 0, configs)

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


    if configs["box"]:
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
                
                if configs["portal"]:
                    for other in fruits:
                            other.kill()
                            player.head.x, player.head.y = other.x, other.y
                                            
                if configs["crumble"]:
                    for seg in player:
                        if seg is not player.head:
                            wall = Wall(seg.x,seg.y,40,"grey")
                
                if not configs["box"]:
                    if not fruits:
                        make_objects(Fruit,"red")
                        if configs["wall"]:
                            make_objects(Wall,"grey",WALL_SPAWN_AMOUNT)
                        if configs['mine']:
                            make_objects(Mine,"red",MINE_SPAWN_AMOUNT,MINE_SIZE)
                    
                    break

        if configs["box"]:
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
                    if configs["wall"]:
                        make_objects(Wall,"grey",WALL_SPAWN_AMOUNT)
                    if configs["mine"]:
                        make_objects(Mine,"red",MINE_SPAWN_AMOUNT,MINE_SIZE)
                    
                    

        if configs["wall"] or configs["crumble"]:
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
