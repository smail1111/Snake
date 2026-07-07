import pygame
from pixel import Pixel
class Segment(Pixel):
    
    def __init__(self, x, y, size, color):
        super().__init__(x,y,size,color)
        
        self.direction = "R"
        self.next = None

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, [self.x * self.size, self.y * self.size, self.size, self.size])
        pygame.draw.rect(screen, "black", [self.x * self.size, self.y * self.size, self.size, self.size], 5)

    def update(self, player):
        if self.next != None:
            self.x = self.next.x
            self.y = self.next.y
        
        else:
            keys = pygame.key.get_pressed()
            dir = self.direction
            
            if dir in "RL":
                if keys[pygame.K_UP]:
                    self.direction = "U"
                
                if keys[pygame.K_DOWN]:
                    self.direction = "D"
        
            elif dir in "UD":
                if keys[pygame.K_RIGHT]:
                    self.direction = "R"
                
                if keys[pygame.K_LEFT]:
                    self.direction = "L"

            if self.direction == "U":
                self.y -= 1
            
            elif self.direction =="D":
                self.y += 1
            
            elif self.direction == "R":
                self.x += 1
            
            elif self.direction == "L":
                self.x -= 1