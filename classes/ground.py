import pygame
from config import SPRITES_SRC, WINDOW_HEIGHT, WINDOW_WIDTH, SPEED

class Ground(pygame.sprite.Sprite):
    
    def __init__(self):
        super().__init__()  # Forma mais moderna de chamar o init da classe pai
        
        # Carrega e prepara o sprite do chão
        self.sprite_sheet = pygame.image.load(SPRITES_SRC).convert_alpha()
        self.image = self.get_sprite(2, 54, 1199, 13)
        
        # Cria os dois segmentos do chão
        self.segments = []
        for i in range(2):
            rect = self.image.get_rect()
            rect.bottomleft = (i * rect.width, WINDOW_HEIGHT - 100)
            self.segments.append(rect)
        
        # Rect principal para compatibilidade com grupo de sprites
        self.rect = self.segments[0].copy()
        
        # Velocidade atual (dinâmica, baseada no score)
        self.current_speed = SPEED

    def get_sprite(self, x, y, w, h):
        """Corta e retorna um pedaço do spritesheet"""
        sprite = pygame.Surface((w, h), pygame.SRCALPHA)
        sprite.blit(self.sprite_sheet, (0, 0), pygame.Rect(x, y, w, h))
        return sprite

    def update(self):
        # Move todos os segmentos usando a velocidade atual
        for segment in self.segments:
            segment.x -= self.current_speed
            
            # Se saiu da tela, reposiciona após o outro segmento
            if segment.right <= 0:
                # Encontra o segmento mais à direita
                rightmost = max(self.segments, key=lambda r: r.right)
                segment.left = rightmost.right - self.current_speed
    
    def update_speed(self, score_value):
        match score_value:
            case _ if score_value >= 700:
                self.current_speed = SPEED + 10
            case _ if score_value >= 500:
                self.current_speed = SPEED + 9
            case _ if score_value >= 400:
                self.current_speed = SPEED + 6
            case _ if score_value >= 300:
                self.current_speed = SPEED + 4
            case _ if score_value >= 100:
                self.current_speed = SPEED + 2
            case _:
                self.current_speed = SPEED
                    
    def draw(self, surface):
        # Desenha todos os segmentos
        for segment in self.segments:
            surface.blit(self.image, segment)

    