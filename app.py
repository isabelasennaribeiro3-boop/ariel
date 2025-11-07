import pygame, random, math

pygame.init()
pygame.mixer.init()



# === TELA ===
tela = pygame.display.set_mode((400, 400))
pygame.display.set_caption("Jogo com Glitter ✨ e Som 🔊")
relogio = pygame.time.Clock()

# === OBJETOS ===
player = pygame.Rect(200, 200, 30, 30)
alvo = pygame.Rect(random.randint(0, 370), random.randint(0, 370), 30, 30)

# === GLITTER ===
particulas = []  # [x, y, raio, cor, vx, vy, vida]

def criar_glitter(x, y):
    for i in range(8):  # número de partículas por movimento
        angulo = random.uniform(0, 2 * math.pi)
        velocidade = random.uniform(0.5, 2)
        cor = random.choice([
            (255, 192, 203),  # rosa claro
            (255, 105, 180),  # pink
            (255, 255, 255),  # branco
            (255, 182, 193)   # rosa bebê
        ])
        particulas.append([
            x, y, random.randint(2, 4), cor,
            math.cos(angulo) * velocidade,
            math.sin(angulo) * velocidade,
            30  # tempo de vida (frames)
        ])

def atualizar_glitter():
    for p in particulas[:]:
        p[0] += p[4]
        p[1] += p[5]
        p[6] -= 1
        p[2] = max(0, p[2] - 0.05)
        if p[6] <= 0:
            particulas.remove(p)

def desenhar_glitter():
    for p in particulas:
        superficie = pygame.Surface((10, 10), pygame.SRCALPHA)
        alpha = max(0, int(255 * (p[6] / 30)))  # vai ficando transparente
        pygame.draw.circle(superficie, (*p[3], alpha), (5, 5), int(p[2]))
        tela.blit(superficie, (p[0]-5, p[1]-5))

# === LOOP PRINCIPAL ===
while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            exit()

    teclas = pygame.key.get_pressed()
    moveu = False

    if teclas[pygame.K_LEFT]:
        player.x -= 5
        moveu = True
    if teclas[pygame.K_RIGHT]:
        player.x += 5
        moveu = True
    if teclas[pygame.K_UP]:
        player.y -= 5
        moveu = True
    if teclas[pygame.K_DOWN]:
        player.y += 5
        moveu = True

    # cria glitter se o player se moveu
    if moveu:
        criar_glitter(player.centerx, player.centery)

    # som e nova posição do alvo se colidir
    if player.colliderect(alvo):
        alvo.x = random.randint(0, 370)
        alvo.y = random.randint(0, 370)

    # === DESENHO ===
    tela.fill((20, 20, 30))  # fundo escuro p/ destacar o glitter
    atualizar_glitter()
    desenhar_glitter()
    pygame.draw.rect(tela, (193, 28, 132), player)
    pygame.draw.rect(tela, (255, 181, 192), alvo)
    pygame.display.update()


    relogio.tick(60)
