## Dino Game (Pygame)

Um clone do jogo do dinossauro (Chrome Dino) feito em Python com Pygame.

### Recursos
- **Player**: corre, pula, abaixa e faz fast fall (cai mais rápido ao segurar ↓ no ar)
- **Obstáculos**: cactos e pássaros com velocidades dinâmicas
- **Cenário**: chão com rolagem contínua e nuvens no plano de fundo
- **Placar**: pontuação crescente exibida na tela
- **Colisão precisa**: colisão pixel-perfect usando máscaras; o jogo encerra ao colidir

### Requisitos
- Python 3.10+
- Pygame 2.x

### Como rodar (Windows / PowerShell)
```bash
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install pygame
python main.py
```

### Controles
- **Espaço** ou **Seta para cima**: pular
- **Seta para baixo (no chão)**: abaixar
- **Seta para baixo (no ar)**: fast fall (cair mais rápido)

### Estrutura do projeto
```text
dino/
  classes/
    Bird.py
    Cactus.py
    Cloud.py
    Ground.py
    Player.py
    Score.py
  images/
    dino-sprites.png
    dino-sprites-larger.png
  config.py
  main.py
```

### Configurações úteis (`config.py`)
- **WINDOW_WIDTH / WINDOW_HEIGHT**: dimensões da janela
- **SPEED / FPS**: velocidade base e taxa de frames
- **GRAVITY / JUMP_SPEED**: física de queda e pulo
- **GROUND_HEIGHT**: altura do chão

### Detalhes de implementação
- **Nuvens atrás de tudo**: desenhadas primeiro em um `Group` separado (`cloud_sprites`).
- **Velocidade dinâmica**: chão, cactos e pássaros aumentam a velocidade de acordo com a pontuação.
- **Colisão por máscara**: cada sprite possui `self.mask = pygame.mask.from_surface(self.image)`. Para `Player` e `Bird`, a máscara é atualizada quando a animação muda de frame. A checagem usa `pygame.sprite.collide_mask`.

### Problemas comuns
- Se `pygame` não for encontrado, ative a venv e rode `pip install pygame`.
- Em erros de vídeo/SDL, tente atualizar drivers e rodar em janela normal (sem fullscreen).

### Próximos passos (ideias)
- Tela de Game Over e opção de reiniciar
- Sons (pulo, colisão, pontuação)
- Dificuldade progressiva mais suave e novos tipos de obstáculos


