import pygame
import random
import colorsys
from config import SPRITES_SRC, GRAVITY, JUMP_SPEED, GROUND_HEIGHT, SPEED


class Player(pygame.sprite.Sprite):
    def __init__(self, x: int = 100, y: int = 100, is_AI: bool = True):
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
        
        # Carrega todos os frames e aplica variação de cor (colorize) ampla via HSV
        # Isso gera toda a paleta (inclui vermelhos, marrons, etc.)
        hue_deg = random.randint(0, 359)
        sat = 0.6 + random.random() * 0.4  # 0.6..1.0 (cores vivas)
        val = 0.6 + random.random() * 0.4  # 0.6..1.0 (permite tons mais escuros, ex. marrom)
        for anim_name, frames in self.animations.items():
            base_frames = [self.get_sprite(*frame) for frame in frames]
            tinted_frames = [self._colorize_with_hsv(frame, hue_deg, sat, val) for frame in base_frames]
            self.sprites[anim_name] = tinted_frames

        self.current_sprite = 0
        self.image = self.sprites[self.current_animation][0]
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.mask = pygame.mask.from_surface(self.image)

        # Física
        self.velocity_y = 0
        self.is_jumping = False
        self.is_frozen = False
        self.is_AI = is_AI

    def get_sprite(self, x, y, w, h):
        """Corta a imagem do spritesheet"""
        sprite = pygame.Surface((w, h), pygame.SRCALPHA)
        sprite.blit(self.sprite_sheet, (0, 0), pygame.Rect(x, y, w, h))
        return sprite

    def _colorize_with_hsv(self, image: pygame.Surface, hue_deg: int, sat: float, val: float) -> pygame.Surface:
        w, h = image.get_size()
        result = pygame.Surface((w, h), pygame.SRCALPHA)
        # Cor alvo a partir de HSV aleatório
        cr, cg, cb = colorsys.hsv_to_rgb(hue_deg / 360.0, sat, val)
        cr, cg, cb = int(cr * 255), int(cg * 255), int(cb * 255)
        for y in range(h):
            for x in range(w):
                r, g, b, a = image.get_at((x, y))
                if a == 0:
                    continue
                # Luminância (mantém sombreamento do sprite original)
                luminance = (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255.0
                rr = int(cr * luminance)
                gg = int(cg * luminance)
                bb = int(cb * luminance)
                result.set_at((x, y), (rr, gg, bb, a))
        return result

    def change_animation(self, animation_name):
        """Muda para uma nova animação"""
        if animation_name in self.animations and animation_name != self.current_animation:
            self.current_animation = animation_name
            self.current_sprite = 0
    
    def jump(self):
        """Faz o dinossauro pular se estiver no chão"""
        if self.is_frozen:
            return
        if self.rect.bottom >= GROUND_HEIGHT and not self.is_jumping:
            self.velocity_y = JUMP_SPEED
            self.is_jumping = True

    def update(self):
        if self.is_frozen:
            self.rect.x -= SPEED
            if self.rect.x < 0:
                self.kill()
            return
        # Verifica teclas pressionadas
        keys = pygame.key.get_pressed()
        
        # Pulo (tecla espaço ou seta para cima)
        if (keys[pygame.K_SPACE] or keys[pygame.K_UP]) and not self.is_jumping and not self.is_AI:
            self.jump()
        
        # Abaixar (seta para baixo) no chão
        if keys[pygame.K_DOWN] and not self.is_jumping and not self.is_AI:
            self.change_animation('lowered')
        elif keys[pygame.K_DOWN] and self.is_jumping and not self.is_AI:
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
