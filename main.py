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
from classes.Cloud import Cloud

pygame.init()

if __name__ == "__main__":
    window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Dino Game")

    #Group de sprites
    all_sprites = pygame.sprite.Group()
    cloud_sprites = pygame.sprite.Group()
    cactus_group = pygame.sprite.Group()  # Grupo específico para os cactus
    bird_sprites = pygame.sprite.Group()  # Grupo específico para os pássaros
    
    #Instanciando sprites
    player = Player()
    ground = Ground()
    score = Score()
    cloud = Cloud(300, WINDOW_HEIGHT - 200)
    all_sprites.add(player, ground, score)
    cloud_sprites.add(cloud)
    
    #Clock
    clock = pygame.time.Clock()
    
    #Variáveis para controle de spawn dos cactus
    last_cactus_spawn = pygame.time.get_ticks()
    cactus_spawn_delay = random.randint(700, 2000)  # Tempo em milissegundos entre cada spawn de cactus
    
    #Variáveis para controle de spawn dos pássaros
    last_bird_spawn = pygame.time.get_ticks()
    bird_spawn_delay = random.randint(700, 2000)  # Tempo em milissegundos entre cada spawn de pássaro
    
    #Variáveis para controle de spawn das nuvens
    last_cloud_spawn = pygame.time.get_ticks()
    cloud_spawn_delay = random.randint(1000, 2000)  # Tempo em milissegundos entre cada spawn de nuvem
    
    #Loop principal
    while True:
        clock.tick(FPS)
        window.fill(WHITE)
        
        # Lógica para spawnar novos cactus
        current_time = pygame.time.get_ticks()
        if current_time - last_cactus_spawn > cactus_spawn_delay:
            new_cactus = Cactus()
            all_sprites.add(new_cactus)
            cactus_group.add(new_cactus)
            last_cactus_spawn = current_time
            # Gera um novo delay aleatório para o próximo cacto
            # cactus_spawn_delay = random.randint(100, 2000)
            match score.value:
                case _ if score.value >= 400:
                    cactus_spawn_delay = random.randint(500, 700)
                case _ if score.value >= 300:
                    cactus_spawn_delay = random.randint(520, 1000)
                case _ if score.value >= 100:
                    cactus_spawn_delay = random.randint(650, 1500)
                case _:
                    cactus_spawn_delay = random.randint(700, 2000)

        #lógica para spawnar novos pássaros a partir dos 200 pontos
        if score.value >= 200:
            if current_time - last_bird_spawn > bird_spawn_delay:
                new_bird = Bird(WINDOW_WIDTH, WINDOW_HEIGHT - random.randint(150, 180), score.value)
                all_sprites.add(new_bird)
                bird_sprites.add(new_bird)
                last_bird_spawn = current_time
                # Gera um novo delay aleatório para o próximo pássaro
                bird_spawn_delay = random.randint(700, 10000)

        #lógica para spawnar novos nuvens o tempo inteiro
        if current_time - last_cloud_spawn > cloud_spawn_delay:
            new_cloud = Cloud(WINDOW_WIDTH, WINDOW_HEIGHT - random.randint(150, 230))
            cloud_sprites.add(new_cloud)
            last_cloud_spawn = current_time
            cloud_spawn_delay = random.randint(1000, 2000)
        
        # Atualiza velocidades dinâmicas com base no score
        ground.update_speed(score.value)
        for sprite in all_sprites:
            if isinstance(sprite, Cactus):
                sprite.update_speed(score.value)
        
        # Atualiza todos os sprites (usam suas velocidades atuais)
        cloud_sprites.update()
        all_sprites.update()
        
        # Verifica colisões (player x obstáculos)
        if (pygame.sprite.spritecollide(player, cactus_group, False, pygame.sprite.collide_mask) or
            pygame.sprite.spritecollide(player, bird_sprites, False, pygame.sprite.collide_mask)):
            pygame.quit()
            exit()

        # Desenha as nuvens primeiro (atrás de tudo)
        cloud_sprites.draw(window)
        # Desenha o player e outros sprites
        all_sprites.draw(window)
        
        # Desenha o chão separadamente
        ground.draw(window)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
        
        pygame.display.flip()
        