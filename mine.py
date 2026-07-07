import pygame
import sys
from pixel import Pixel
from constants import *

class Mine(Pixel):
    def __init__(self,x,y,size,color):
        super().__init__(x,y,size,color)
        self.active = False
        self.timer = MINE_TIMER
    
    def draw(self, screen):
        if self.timer < 1:
            pygame.draw.rect(screen,self.color,[self.x * 40, self.y * 40, self.size, self.size])
            pygame.draw.rect(screen,"black",[self.x * 40, self.y * 40, self.size, self.size], 3)
            self.kill()
        else:
            pygame.draw.rect(screen,self.color,[self.x * 40, self.y * 40, self.size, self.size], 5)
            pygame.draw.rect(screen,"black",[self.x * 40, self.y * 40, self.size, self.size], 3)
    
    def update(self,player):
        if self.overlaps(player.head):
            self.active = True
        if self.active:
            self.timer -= 1
            if self.timer < 1:
                if self.overlaps(player.head):
                    sys.exit()