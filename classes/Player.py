import pygame
from config import SPRITES_SRC, GRAVITY, JUMP_SPEED, GROUND_HEIGHT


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
        self.mask = pygame.mask.from_surface(self.image)

        # Física
        self.velocity_y = 0
        self.is_jumping = False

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
    
    def jump(self):
        """Faz o dinossauro pular se estiver no chão"""
        if self.rect.bottom >= GROUND_HEIGHT and not self.is_jumping:
            self.velocity_y = JUMP_SPEED
            self.is_jumping = True

    def update(self):
        # Verifica teclas pressionadas
        keys = pygame.key.get_pressed()
        
        # Pulo (tecla espaço ou seta para cima)
        if (keys[pygame.K_SPACE] or keys[pygame.K_UP]) and not self.is_jumping:
            self.jump()
        
        # Abaixar (seta para baixo) no chão
        if keys[pygame.K_DOWN] and not self.is_jumping:
            self.change_animation('lowered')
        elif keys[pygame.K_DOWN] and self.is_jumping:
            # Fast fall: aceleração extra para baixo enquanto no ar e segurando para baixo
            self.velocity_y += GRAVITY * 10
        else:
            self.change_animation('run')
        
        # Aplica gravidade
        self.velocity_y += GRAVITY
        self.rect.y += self.velocity_y
        
        # Verifica colisão com o chão
        if self.rect.bottom > GROUND_HEIGHT:
            self.rect.bottom = GROUND_HEIGHT
            self.velocity_y = 0
            self.is_jumping = False
        
        # Atualiza o frame atual da animação
        if self.current_animation in self.sprites:
            self.current_sprite = (self.current_sprite + 0.25) % len(self.sprites[self.current_animation])
            self.image = self.sprites[self.current_animation][int(self.current_sprite)]
            self.mask = pygame.mask.from_surface(self.image)
