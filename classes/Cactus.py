import pygame
from config import SPRITES_SRC, WINDOW_HEIGHT, WINDOW_WIDTH, SPEED_GROUND
import random

class Cactus(pygame.sprite.Sprite):

    def __init__(self):
        super().__init__()
        self.spritesheet = pygame.image.load(SPRITES_SRC).convert_alpha()
        #variações de cactus
        self.cactus_variations = {
            "medium": (332, 2, 48, 49),
            "twocactus1": (332, 2, 49, 49),
            "twocactus2": (382, 2, 49, 49),
            "huge": (431, 2, 50, 49),
            "small": (228, 2, 50, 35),
            "tiny": (279, 2, 47, 35),
            "singleSmall": (313, 2, 17, 35),
        }
        self.image = self.spritesheet.subsurface(pygame.Rect(random.choice(list(self.cactus_variations.values()))))
        self.rect = self.image.get_rect()
        self.rect.bottomleft = (WINDOW_WIDTH, WINDOW_HEIGHT - 100)
    
    def update(self):
        self.rect.x -= SPEED_GROUND  # Usa a velocidade específica dos cactus
        if self.rect.right < 0:
            self.kill()