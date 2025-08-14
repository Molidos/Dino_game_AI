import pygame
from config import SPRITES_SRC


class Player(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)

        # Carrega o spritesheet
        self.sprite_sheet = pygame.image.load(SPRITES_SRC).convert_alpha()

        # Mapeamento preciso dos frames do dinossauro correndo
        self.animations = {
            'run': [
                (936, 2, 44, 47),  # Frame 1
                (980, 2, 44, 47)   # Frame 2
            ],
            'idle': [
                (847, 2, 44, 47)   # Parado
            ],
			'lowered': [
				(1112, 2, 59, 47), # Frame 1
				(1171, 2, 59, 47)  # Frame 2
			]
            # Você pode adicionar 'duck', 'dead', 'jump', etc
        }

        # Estado atual da animação
        self.current_animation = 'run'
        self.sprites = {}
        
        # Carrega todos os frames de todas as animações
        for anim_name, frames in self.animations.items():
            self.sprites[anim_name] = [self.get_sprite(*frame) for frame in frames]

        self.current_sprite = 0
        self.image = self.sprites[self.current_animation][0]
        self.rect = self.image.get_rect()
        self.rect.topleft = (100, 100)

    def get_sprite(self, x, y, w, h):
        """Corta a imagem do spritesheet"""
        sprite = pygame.Surface((w, h), pygame.SRCALPHA)
        sprite.blit(self.sprite_sheet, (0, 0), pygame.Rect(x, y, w, h))
        return sprite

    def change_animation(self, animation_name):
        """Muda para uma nova animação"""
        if animation_name in self.animations and animation_name != self.current_animation:
            self.current_animation = animation_name
            self.current_sprite = 0
    
    def update(self):
        # Verifica teclas pressionadas
        keys = pygame.key.get_pressed()
        
        # Seta para baixo pressionada -> animação lowered
        if keys[pygame.K_DOWN]:
            self.change_animation('lowered')
        else:
            self.change_animation('run')
        
        # Atualiza o frame atual da animação
        if self.current_animation in self.sprites:
            self.current_sprite = (self.current_sprite + 0.25) % len(self.sprites[self.current_animation])
            self.image = self.sprites[self.current_animation][int(self.current_sprite)]
