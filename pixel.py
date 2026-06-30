import pygame

class Pixel(pygame.sprite.Sprite):
    def __init__(self,x,y,size,color):
        super().__init__(self.containers)
        self.x = x
        self.y = y
        self.size = size
        self.color = color

    def overlaps(self, pixel):
        return self.x == pixel.x and self.y == pixel.y