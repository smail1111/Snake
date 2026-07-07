import pygame
from constants import *
from pixel import Pixel
class Fruit(Pixel):
    def __init__(self,x,y,size,color):
        super().__init__(x,y,size,color)
    
    def draw(self,screen):
        pygame.draw.rect(screen, self.color, [self.x * self.size, self.y * self.size, self.size, self.size])
        pygame.draw.rect(screen, "black", [self.x * self.size, self.y * self.size, self.size, self.size], 5)