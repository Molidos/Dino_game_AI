import pygame
from config import SPRITES_SRC, WINDOW_WIDTH


class Score(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        # Carrega o spritesheet
        self.spritesheet = pygame.image.load(SPRITES_SRC).convert_alpha()

        # Parâmetros do strip de dígitos (ajuste conforme seu spritesheet)
        # Assumindo 10 dígitos em sequência horizontal, todos com mesma largura/altura
        self.DIGITS_X = 654      # ajuste: X do primeiro dígito (0)
        self.DIGITS_Y = 2      # ajuste: Y do primeiro dígito (0)
        self.DIGIT_W = 10     # ajuste: largura de cada dígito
        self.DIGIT_H = 12      # ajuste: altura de cada dígito
        self.SCALE = 1         # escala visual (2x)
        self.SPACING = 1       # espaçamento entre dígitos renderizados

        # Pré-carrega imagens dos dígitos 0-9
        self.digit_images = self._load_digit_images()
        self.digit_w = self.DIGIT_W * self.SCALE
        self.digit_h = self.DIGIT_H * self.SCALE
        self.NUM_DIGITS = 5
        self.MAX_VALUE = 100000

        # Estado do placar
        self.value = 0
        self.ticks = 0

        # Render inicial
        self.image = pygame.Surface((self.digit_w, self.digit_h), pygame.SRCALPHA)
        self.rect = self.image.get_rect()
        self.rect.topright = (WINDOW_WIDTH - 20, 20)
        self._render()

    def _load_digit_images(self):
        images = []
        for i in range(10):
            src_rect = pygame.Rect(
                self.DIGITS_X + i * self.DIGIT_W,
                self.DIGITS_Y,
                self.DIGIT_W,
                self.DIGIT_H,
            )
            digit = pygame.Surface((self.DIGIT_W, self.DIGIT_H), pygame.SRCALPHA)
            digit.blit(self.spritesheet, (0, 0), src_rect)
            if self.SCALE != 1:
                digit = pygame.transform.scale(digit, (self.DIGIT_W * self.SCALE, self.DIGIT_H * self.SCALE))
            images.append(digit)
        return images

    def _render(self):
        # Converte valor em string com zeros à esquerda (5 casas). Em 100000 mostra 6 dígitos.
        value_to_show = min(self.value, self.MAX_VALUE)
        text = str(value_to_show)
        if value_to_show < self.MAX_VALUE:
            text = text.zfill(self.NUM_DIGITS)

        total_w = len(text) * self.digit_w + max(0, len(text) - 1) * self.SPACING
        surf = pygame.Surface((total_w, self.digit_h), pygame.SRCALPHA)

        x = 0
        for ch in text:
            img = self.digit_images[int(ch)]
            surf.blit(img, (x, 0))
            x += self.digit_w + self.SPACING

        # Mantém canto superior direito fixo
        old_topright = self.rect.topright
        self.image = surf
        self.rect = self.image.get_rect()
        self.rect.topright = old_topright

    def update(self):
        # Incrementa score baseado em ticks (ajuste a taxa conforme necessário)
        if self.value >= self.MAX_VALUE:
            return
        self.ticks += 1
        if self.ticks % 5 == 0:
            self.value += 1
            self._render()
