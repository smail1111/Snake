import pygame
import sys
from pixel import Pixel
from constants import *

class Box(Pixel):
    def __init__(self,x,y,size,color):
        super().__init__(x,y,size,color)
        self.direction = None
    def draw(self,screen):
        pygame.draw.rect(screen, self.color, [self.x * self.size, self.y * self.size, self.size, self.size])

    def update(self,player,boxes):

        if self.overlaps(player.head):
            if player.head.direction == "U":
                self.y -= 1
                self.direction = "U"
            elif player.head.direction == "D":
                self.y += 1
                self.direction = "D"
            elif player.head.direction == "R":
                self.x += 1
                self.direction = "R"
            elif player.head.direction == "L":
                self.x -= 1
                self.direction = "L"
            
        for box in boxes:
            if self.overlaps(box) and box is not self:
                sys.exit()
            
        if self.x < 0 or self.x > GRID_SIZE - 1 or self.y < 0 or self.y > GRID_SIZE - 1:
            self.kill()