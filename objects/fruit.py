from objects.pixel import Pixel
import pygame

class Fruit(Pixel):

    def __init__(self, x: int, y: int, size: int, color: str | tuple[int, int, int]) -> None:
        super().__init__(x,y,size,color)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.rect(screen, self.color, [self.x * self.size, self.y * self.size, self.size, self.size])
        pygame.draw.rect(screen, "black", [self.x * self.size, self.y * self.size, self.size, self.size], 5)
