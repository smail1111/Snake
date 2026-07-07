import pygame
import sys
from pixel import Pixel
from hole import Hole
from constants import *

class Box(Pixel):
    
    def __init__(self,x,y,size,color):
        super().__init__(x,y,size,color)
        self.direction = None
    def draw(self,screen):
        pygame.draw.rect(screen, self.color, [self.x * self.size, self.y * self.size, self.size, self.size])
        pygame.draw.rect(screen, "black", [self.x * self.size, self.y * self.size, self.size, self.size], 5)

    def update(self, player, pixels):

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
            
        for pixel in pixels:
            if not isinstance(pixel, Hole) and pixel is not self:
                if self.overlaps(pixel):
                    sys.exit()
            
        if self.x < 0 or self.x > GRID_SIZE - 1 or self.y < 0 or self.y > GRID_SIZE - 1:
            self.kill()