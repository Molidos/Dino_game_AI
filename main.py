import pygame
from pygame.locals import *
from sys import exit
import random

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

    #Group de sprites
    all_sprites = pygame.sprite.Group()
    #cactus_group = pygame.sprite.Group()  # Grupo específico para os cactus
    
    #Instanciando sprites
    player = Player()
    ground = Ground()
    score = Score()
    bird = Bird()
    all_sprites.add(player, ground, score, bird)
    
    #Clock
    clock = pygame.time.Clock()
    
    #Variáveis para controle de spawn dos cactus
    last_cactus_spawn = pygame.time.get_ticks()
    cactus_spawn_delay = random.randint(100, 2000)  # Tempo em milissegundos entre cada spawn de cactus
    
    #Loop principal
    while True:
        clock.tick(FPS)
        window.fill(WHITE)
        
        # Lógica para spawnar novos cactus
        current_time = pygame.time.get_ticks()
        if current_time - last_cactus_spawn > cactus_spawn_delay:
            new_cactus = Cactus()
            all_sprites.add(new_cactus)
            last_cactus_spawn = current_time
            # Gera um novo delay aleatório para o próximo cacto
            cactus_spawn_delay = random.randint(100, 2000)
        
        # Atualiza todos os sprites
        all_sprites.update()
        
        # Desenha o player e outros sprites
        all_sprites.draw(window)
        
        # Desenha o chão separadamente
        ground.draw(window)
        
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                exit()
        
        pygame.display.flip()
        