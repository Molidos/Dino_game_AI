import pygame
from config import SPRITES_SRC, WINDOW_HEIGHT, WINDOW_WIDTH

class Ground(pygame.sprite.Sprite):
    SPEED = 10  # Velocidade de movimento do chão
    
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
        self.rect = self.segments[0]

    def get_sprite(self, x, y, w, h):
        """Corta e retorna um pedaço do spritesheet"""
        sprite = pygame.Surface((w, h), pygame.SRCALPHA)
        sprite.blit(self.sprite_sheet, (0, 0), pygame.Rect(x, y, w, h))
        return sprite

    def update(self):
        # Move todos os segmentos
        for segment in self.segments:
            segment.x -= self.SPEED
            
            # Se saiu da tela, reposiciona após o outro segmento
            if segment.right <= 0:
                # Encontra o segmento mais à direita
                rightmost = max(self.segments, key=lambda r: r.right)
                segment.left = rightmost.right - self.SPEED
            
    def draw(self, surface):
        # Desenha todos os segmentos
        for segment in self.segments:
            surface.blit(self.image, segment)

    