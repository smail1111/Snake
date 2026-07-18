from constants import SNAKE_COLOR, GRID_SIZE
from objects.segment import Segment
import pygame
import sys

class Snake(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.Group, ...]

    def __init__(self, x: int, y: int, configs: dict[str, bool]) -> None:
        if hasattr(self, "containers"):
            super().__init__(*self.containers)

        self.tail = Segment(x,y,40,SNAKE_COLOR)
        self.head = self.tail

        self.configs = configs

    def draw(self, screen: pygame.Surface) -> None:
        for seg in self:
            seg.draw(screen)


    def update(self, _) -> None:
        for seg in self:
            seg.update()


        if self.configs["loop"]:
            if self.head.x < 0:
                self.head.x = GRID_SIZE - 1
            elif self.head.x > GRID_SIZE - 1:
                self.head.x = 0
            elif self.head.y < 0:
                self.head.y = GRID_SIZE - 1
            elif self.head.y > GRID_SIZE - 1:
                self.head.y = 0

        elif self.head.x < 0 or self.head.x > GRID_SIZE - 1 or self.head.y < 0 or self.head.y > GRID_SIZE - 1:
            sys.exit()


        for seg in self:
            if seg.overlaps(self.head) and seg is not self.head:
                sys.exit()


    def add_segment(self) -> None:
        seg = Segment(-100,-100,40,SNAKE_COLOR)
        seg.next = self.tail
        self.tail = seg


    def __iter__(self):
        seg = self.tail
        while seg:
            yield seg
            seg = seg.next
