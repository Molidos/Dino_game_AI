import pygame
from config import SPRITES_SRC, WINDOW_HEIGHT, WINDOW_WIDTH

class Bird(pygame.sprite.Sprite):
    SPEED = 9
    def __init__(self):
        super().__init__()
        self.spritesheet = pygame.image.load(SPRITES_SRC).convert_alpha()
        self.animation = [
            (134, 2, 46, 33),
            (180, 2, 46, 28)
        ]
        self.image = self.spritesheet.subsurface(pygame.Rect(134, 8, 46, 33))
        self.rect = self.image.get_rect()
        self.rect.bottomleft = (WINDOW_WIDTH, WINDOW_HEIGHT - 200)
        self.current_frame = 0
    
    def update(self):
        print("testando bird")
        self.rect.x -= self.SPEED
        if self.rect.right < 0:
            self.kill()
        #Atualiza o frame atual da animação
        self.current_frame = (self.current_frame + 0.25) % len(self.animation)
        self.image = self.spritesheet.subsurface(self.animation[int(self.current_frame)])