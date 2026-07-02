import pygame
import sys
from segment import Segment
from constants import *

class Snake(pygame.sprite.Sprite):
    def __init__(self, x, y, configs):
        super().__init__(self.containers)
        
        self.tail = Segment(x,y,40,SNAKE_COLOR)
        self.head = self.tail
        
        self.configs = configs
    
    def draw(self, screen):
        for seg in self:
            seg.draw(screen)

    
    def update(self, player):
        for seg in self:
            seg.update(player)

        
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
            print("Game Over!")
            print(f"Score: {sum(1 for seg in self)}")
            sys.exit()
        
        
        for seg in self:
            if seg.overlaps(self.head) and seg is not self.head:
                print("Game Over!")
                print(f"Score: {sum(1 for seg in self)}")
                sys.exit()


    def add_segment(self):
        seg = Segment(-100,-100,40,SNAKE_COLOR)
        seg.next = self.tail
        self.tail = seg

    
    def __iter__(self):
        seg = self.tail
        while seg:
            yield seg
            seg = seg.next