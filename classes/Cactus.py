import pygame
from config import SPRITES_SRC, WINDOW_HEIGHT, WINDOW_WIDTH, SPEED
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
        self.mask = pygame.mask.from_surface(self.image)
        
        # Velocidade atual (dinâmica, baseada no score)
        self.current_speed = SPEED
    
    def update(self):
        # Move usando a velocidade atual
        self.rect.x -= self.current_speed
        if self.rect.right < 0:
            self.kill()
    
    def update_speed(self, score_value):
        match score_value:
            case _ if score_value >= 700:
                self.current_speed = SPEED + 10
            case _ if score_value >= 500:
                self.current_speed = SPEED + 9
            case _ if score_value >= 400:
                self.current_speed = SPEED + 6
            case _ if score_value >= 300:
                self.current_speed = SPEED + 3
            case _ if score_value >= 100:
                self.current_speed = SPEED + 2
            case _:
                self.current_speed = SPEED