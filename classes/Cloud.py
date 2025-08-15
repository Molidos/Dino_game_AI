import pygame
from config import SPRITES_SRC, WINDOW_HEIGHT, WINDOW_WIDTH

class Cloud(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.spritesheet = pygame.image.load(SPRITES_SRC).convert_alpha()
        self.image = self.spritesheet.subsurface(pygame.Rect(86, 2, 46, 14))
        self.rect = self.image.get_rect()
        self.rect.bottomleft = (x, y)
        self.SPEED = 3

    def update(self):
        self.rect.x -= self.SPEED
        if self.rect.right < 0:
            self.kill()
            