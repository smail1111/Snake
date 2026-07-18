from constants import MINE_TIMER
from objects.pixel import Pixel
import pygame
import sys

class Mine(Pixel):

    def __init__(self, x: int, y: int, size: int, color: str | tuple[int, int, int]) -> None:
        super().__init__(x,y,size,color)
        self.active = False
        self.timer = MINE_TIMER

    def draw(self, screen: pygame.Surface) -> None:
        if self.timer < 1:
            pygame.draw.rect(screen,self.color,[self.x * 40, self.y * 40, self.size, self.size])
            pygame.draw.rect(screen,"black",[self.x * 40, self.y * 40, self.size, self.size], 3)
            self.kill()
        else:
            pygame.draw.rect(screen,self.color,[self.x * 40, self.y * 40, self.size, self.size], 5)
            pygame.draw.rect(screen,"black",[self.x * 40, self.y * 40, self.size, self.size], 3)

    def update(self, player) -> None:
        if self.overlaps(player.head):
            self.active = True
        if self.active:
            self.timer -= 1
            if self.timer < 1:
                if self.overlaps(player.head):
                    sys.exit()
