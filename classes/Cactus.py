import pygame
from config import SPRITES_SRC, WINDOW_HEIGHT, WINDOW_WIDTH

class Cactus(pygame.sprite.Sprite):
    SPEED = 10
    def __init__(self):
        super().__init__()
        self.spritesheet = pygame.image.load(SPRITES_SRC).convert_alpha()
        self.image = self.spritesheet.subsurface(pygame.Rect(332, 2, 48, 49))
        self.rect = self.image.get_rect()
        self.rect.bottomleft = (WINDOW_WIDTH, WINDOW_HEIGHT - 100)
    
    def update(self):
        print("testando cactus")
        self.rect.x -= self.SPEED
        if self.rect.right < 0:
            self.kill()