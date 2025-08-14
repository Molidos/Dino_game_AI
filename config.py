import os

# Diretórios e Assets
MAIN_DIR = os.path.dirname(__file__)
SPRITES_SRC = os.path.join(MAIN_DIR, "images", "dino-sprites.png")

# Configurações da janela
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 600
FPS = 30

# Física
GRAVITY = 0.8
JUMP_SPEED = -16
GROUND_HEIGHT = WINDOW_HEIGHT - 100

# Cores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)