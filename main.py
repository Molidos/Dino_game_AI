import pygame
from pygame.locals import *
from sys import exit

from config import *
from classes.Player import Player
from classes.Ground import Ground
from classes.Score import Score
from classes.Cactus import Cactus
from classes.Bird import Bird

pygame.init()

if __name__ == "__main__":
    window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Dino Game")

    all_sprites = pygame.sprite.Group()
    player = Player()
    ground = Ground()
    score = Score()
    cactus = Cactus()
    bird = Bird()
    all_sprites.add(player, ground, score, cactus, bird)
    clock = pygame.time.Clock()
    
    while True:
        clock.tick(FPS)
        window.fill(WHITE)
        
        # Atualiza todos os sprites
        all_sprites.update()
        
        # Desenha o player
        all_sprites.draw(window)
        
        # Desenha o chão separadamente
        ground.draw(window)
        
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                exit()
        
        pygame.display.flip()
        