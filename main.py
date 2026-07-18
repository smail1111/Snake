from constants import FRUIT_SPAWN_AMOUNT, WALL_SPAWN_AMOUNT, MINE_SPAWN_AMOUNT, MINE_SIZE, GRID_SIZE, GAME_SPEED
from objects.segment import Segment
from objects.player import Snake
from objects.fruit import Fruit
from objects.hole import Hole
from objects.wall import Wall
from objects.mine import Mine
from objects.box import Box
import pygame

#SETTING GLOBAL INITIALS
pygame.init()

SCREEN_SIZE = GRID_SIZE * 40

screen = pygame.display.set_mode((SCREEN_SIZE, SCREEN_SIZE))
pygame.display.set_caption("Snake")

def render_text(text: str, color: str | tuple[int, int, int], size: int, position: tuple[int, int]) -> tuple[pygame.Surface, pygame.Rect]:
    text_surface = pygame.font.Font("freesansbold.ttf", size).render(text, True, color)
    rect = text_surface.get_rect()
    rect.center = position
    return text_surface, rect

#SCREEN CENTER COORDINATES
x = SCREEN_SIZE // 2
y = SCREEN_SIZE // 2

#GAME OPTIONS
configs = {
            "box": False,
            "wall": False,
            "crumble": False,
            "portal": False,
            "mine": False,
            "loop": False
        }

def main() -> None:
    # TITLE SCREEN LOOP
    while True:

        screen.fill("black")

        #QUIT GAME
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        keys = pygame.key.get_pressed()

        #RUN GAME
        if keys[pygame.K_RETURN]:
            run_snake(configs)
            return

        #UPDATE GAME OPTIONS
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

        #OUTLINE TITLE
        for i in range (1, SCREEN_SIZE // 48):
            outline, rect = render_text("Snake", "darkgreen", SCREEN_SIZE // 4, (x - i, y - SCREEN_SIZE // 10 + i))
            screen.blit(outline, rect)

        #DRAW TEXT
        title_text, text_rect_3 = render_text(
            "Snake", "lightgreen", SCREEN_SIZE // 4, (x, y - SCREEN_SIZE // 10))

        play_text, text_rect_2 = render_text(
            "Press Enter to Play", "white", SCREEN_SIZE // 12, (x, y + SCREEN_SIZE // 10))

        settings_text, text_rect_1 = render_text(
            f"{str(configs).upper()[1:-1]}", "white", SCREEN_SIZE // 50 , (x, y + SCREEN_SIZE // 3))

        screen.blit(title_text, text_rect_3)
        screen.blit(play_text, text_rect_2)
        screen.blit(settings_text, text_rect_1)

        #UPDATE DISPLAY
        pygame.display.flip()


def run_snake(configs: dict[str, bool]) -> None:
    #SETTING GAME INITIALS
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    pixels = pygame.sprite.Group()
    fruits = pygame.sprite.Group()
    boxes = pygame.sprite.Group()
    holes = pygame.sprite.Group()
    walls = pygame.sprite.Group()

    Snake.containers = (updatable, drawable)
    Fruit.containers = (fruits, drawable, pixels)
    Mine.containers = (drawable, updatable)
    Box.containers = (boxes, drawable, pixels)
    Hole.containers = (holes, drawable, pixels)
    Wall.containers = (walls, drawable, pixels)
    Segment.containers = (pixels,)

    #MAKE PLAYER
    player = Snake(0, 0, configs)

    #SET OF ALL POSSIBLE COORDINATES
    coordinates = set()
    #GENERATE ALL POSSIBLE COORDINATES
    for i in range(0, GRID_SIZE):
        for j in range(0, GRID_SIZE):
            coordinates.add((i,j))

    #MAKE AN OBJECT OF A SPECIFIED TYPE, COLOR, OPTIONAL AMOUNT, AND OPTIONAL SIZE
    def make_objects(Object, color: str | tuple[int, int, int], amount: int=FRUIT_SPAWN_AMOUNT, size: int=1) -> None:
        #SPAWN TWO FRUITS FOR PORTAL MODE
        if configs["portal"] and amount < 2 and Object is Fruit:
            amount = 2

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

            Object(choice[0],choice[1],size*40,color)

    #SPAWN STARTING OBJECTS
    if configs["box"]:
        make_objects(Box, "orange")
        make_objects(Hole, "yellow")
    else:
        make_objects(Fruit,"red")

    clock = pygame.time.Clock()

    while True:
        #GAME LOOP
        screen.fill("lightgreen")

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        for sprite in updatable:
            sprite.update(player)

        for fruit in fruits:
            #PLAYER COLLECTS A FRUIT
            if fruit.overlaps(player.head):
                player.add_segment()
                fruit.kill()

                #TELEPORT PLAYER
                if configs["portal"]:
                    for other in fruits:
                            other.kill()
                            player.head.x, player.head.y = other.x, other.y

                #SPAWN WALLS
                if configs["crumble"]:
                    for seg in player:
                        if seg is not player.head:
                            Wall(seg.x,seg.y,40,"grey")

                #SPAWN NEW OBJECTS
                if not configs["box"]:
                    if not fruits:
                        make_objects(Fruit,"red")
                        if configs["wall"]:
                            make_objects(Wall,"grey",WALL_SPAWN_AMOUNT)
                        if configs['mine']:
                            make_objects(Mine,"red",MINE_SPAWN_AMOUNT,MINE_SIZE)
                    break

        #BOX MODE
        if configs["box"]:
            for box in boxes:
                #PUSH BOX
                if box.overlaps(player.head):
                    box.update(player, pixels)

                    #SPAWN FRUIT IF BOX OVERLAPS HOLE
                    for hole in holes:
                        if box.overlaps(hole):
                            box.kill()
                            hole.kill()
                            Fruit(hole.x, hole.y, 40, "red")

            #SPAWN NEW BOX IF BOX LEAVES SCREEN
            if len(boxes) < len(holes):
                make_objects(Box,"orange",1)

            #SPAWN NEW OBJECTS
            if not holes and not fruits:
                    make_objects(Box, "orange")
                    make_objects(Hole, "yellow")
                    if configs["wall"]:
                        make_objects(Wall,"grey",WALL_SPAWN_AMOUNT)
                    if configs["mine"]:
                        make_objects(Mine,"red",MINE_SPAWN_AMOUNT,MINE_SIZE)

        #WALL MODE
        if configs["wall"] or configs["crumble"]:
            #CHECK IF PLAYER OVERLAPS WALL
            for wall in walls:
                if wall.overlaps(player.head):
                    return

        for sprite in drawable:
            sprite.draw(screen)

        clock.tick(GAME_SPEED)
        pygame.display.flip()


#CALL MAIN
if __name__ == "__main__":
    main()
