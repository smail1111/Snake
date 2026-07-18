import pygame

class Pixel(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.Group, ...]

    def __init__(self, x: int, y: int, size: int, color: str | tuple[int, int, int]):
        if hasattr(self, "containers"):
            super().__init__(*self.containers)

        self.x = x
        self.y = y
        self.size = size
        self.color = color

    def overlaps(self, pixel):
        return (
            pixel.x >= self.x and
            pixel.x <= self. x + self.size/40 - 1 and
            pixel.y >= self.y and
            pixel.y <= self. y + self.size/40 - 1
            )
