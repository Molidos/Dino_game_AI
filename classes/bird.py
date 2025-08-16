import pygame
from config import SPRITES_SRC, WINDOW_HEIGHT, WINDOW_WIDTH

class Bird(pygame.sprite.Sprite):
    SPEED = 6
    def __init__(self, x, y, score):
        super().__init__()
        self.spritesheet = pygame.image.load(SPRITES_SRC).convert_alpha()
        self.animation = [
            (134, 2, 46, 33),
            (180, 2, 46, 28)
        ]
        self.image = self.spritesheet.subsurface(pygame.Rect(134, 8, 46, 33))
        self.rect = self.image.get_rect()
        self.rect.bottomleft = (x, y)
        self.current_frame = 0
        self.score = score
        self.mask = pygame.mask.from_surface(self.image)
        
    def update(self):
        self.rect.x -= self.SPEED

        match self.score:
            case _ if self.score >= 400:
                self.SPEED = 18
            case _ if self.score >= 300:
                self.SPEED = 16
            case _ if self.score >= 200:
                self.SPEED = 14
            case _ if self.score >= 100:
                self.SPEED = 12
            case _:
                self.SPEED = 9
        if self.rect.right < 0:
            self.kill()
        #Atualiza o frame atual da animação
        self.current_frame = (self.current_frame + 0.25) % len(self.animation)
        self.image = self.spritesheet.subsurface(self.animation[int(self.current_frame)])
        self.mask = pygame.mask.from_surface(self.image)