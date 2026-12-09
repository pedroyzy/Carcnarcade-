import pygame
import sys
import random

pygame.init()

# =========================
# CONFIG
# =========================
WIDTH, HEIGHT = 1280, 720
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Carnarcade")

clock = pygame.time.Clock()

# =========================
# MENU
# =========================
menu_original = pygame.image.load("menu.png").convert()
menu_img = pygame.transform.scale(menu_original, (WIDTH, HEIGHT))

# =========================
# CRÉDITOS (IMAGEM)
# =========================
creditos_original = pygame.image.load("creditos.png").convert()
creditos_img = pygame.transform.scale(creditos_original, (WIDTH, HEIGHT))

# =========================
# FONTES
# =========================
font_big = pygame.font.SysFont("arial", 60)
font = pygame.font.SysFont("arial", 30)

estado = "menu"

# BOTÕES
botao_jogar = pygame.Rect(500, 260, 280, 80)
botao_opcoes = pygame.Rect(500, 360, 280, 80)
botao_creditos = pygame.Rect(500, 460, 280, 80)

# =========================
# IMAGENS DO JOGO
# =========================
chao = pygame.transform.scale(pygame.image.load("chao.png"), (WIDTH, HEIGHT))

player_img = pygame.transform.scale(
    pygame.image.load("player.png").convert_alpha(), (90, 90)
)

lixo_img = pygame.transform.scale(
    pygame.image.load("lixo.png").convert_alpha(), (60, 60)
)

cabeca_img = pygame.transform.scale(
    pygame.image.load("cabeca.png").convert_alpha(), (80, 80)
)

moedas = [
    pygame.transform.scale(pygame.image.load("moeda1.png").convert_alpha(), (60, 60)),
    pygame.transform.scale(pygame.image.load("moeda2.png").convert_alpha(), (60, 60)),
    pygame.transform.scale(pygame.image.load("moeda3.png").convert_alpha(), (60, 60)),
]

# =========================
# FUNÇÕES
# =========================
def spawn_lixo():
    if len(lixos) < 8:
        x = random.randint(0, WIDTH - 60)
        y = random.randint(0, HEIGHT - 60)
        lixos.append(pygame.Rect(x, y, 60, 60))

def spawn_moeda():
    if len(moedas_lista) < 5:
        x = random.randint(0, WIDTH - 60)
        y = random.randint(0, HEIGHT - 60)
        moedas_lista.append(pygame.Rect(x, y, 60, 60))

def resetar_jogo():
    global pontuacao, moedas_coletadas
    global cabeca_spawnada, vitoria

    player.x, player.y = 100, 100

    lixos.clear()
    moedas_lista.clear()

    for _ in range(5):
        spawn_lixo()

    for _ in range(3):
        spawn_moeda()

    pontuacao = 0
    moedas_coletadas = 0
    cabeca_spawnada = False
    vitoria = False

# =========================
# VARIÁVEIS
# =========================
player = pygame.Rect(100, 100, 90, 90)

lixos = []
moedas_lista = []

pontuacao = 0
moedas_coletadas = 0

cabeca_spawnada = False
vitoria = False

cabeca = pygame.Rect(600, 300, 80, 80)

frame = 0
timer = 0
vel_anim = 10

vel = 6

# =========================
# TELAS
# =========================
def desenhar_menu():
    screen.blit(menu_img, (0, 0))

def desenhar_jogo():
    global frame, timer, pontuacao, moedas_coletadas, cabeca_spawnada, vitoria

    teclas = pygame.key.get_pressed()

    if teclas[pygame.K_LEFT]:
        player.x -= vel
    if teclas[pygame.K_RIGHT]:
        player.x += vel
    if teclas[pygame.K_UP]:
        player.y -= vel
    if teclas[pygame.K_DOWN]:
        player.y += vel

    player.x = max(0, min(player.x, WIDTH - 90))
    player.y = max(0, min(player.y, HEIGHT - 90))

    # LIXO
    for lixo in lixos[:]:
        if player.colliderect(lixo):
            lixos.remove(lixo)
            pontuacao += 10
            spawn_lixo()

    # MOEDA
    for moeda in moedas_lista[:]:
        if player.colliderect(moeda):
            moedas_lista.remove(moeda)
            moedas_coletadas += 1
            spawn_moeda()

    # CABEÇA
    if moedas_coletadas >= 10:
        cabeca_spawnada = True

    if cabeca_spawnada and player.colliderect(cabeca):
        vitoria = True

    # ANIMAÇÃO MOEDA
    timer += 1
    if timer >= vel_anim:
        frame = (frame + 1) % len(moedas)
        timer = 0

    # DESENHO
    screen.blit(chao, (0, 0))

    for lixo in lixos:
        screen.blit(lixo_img, (lixo.x, lixo.y))

    for moeda in moedas_lista:
        screen.blit(moedas[frame], (moeda.x, moeda.y))

    if cabeca_spawnada:
        screen.blit(cabeca_img, (cabeca.x, cabeca.y))

    screen.blit(player_img, (player.x, player.y))

    txt1 = font.render(f"Pontos: {pontuacao}", True, (0,0,0))
    txt2 = font.render(f"Moedas: {moedas_coletadas}/10", True, (0,0,0))

    screen.blit(txt1, (20, 20))
    screen.blit(txt2, (20, 50))

    if vitoria:
        msg = font_big.render("PARABENS!", True, (0,0,0))
        screen.blit(msg, (450, 300))

def desenhar_creditos():
    screen.blit(creditos_img, (0, 0))

def desenhar_sobre():
    screen.fill((15, 15, 15))

    linhas = [
        "Carnarcade",
        "",
        "Durante o Carnaval de Olinda, o Galo foi destruido.",
        "Agora voce precisa limpar a cidade e reconstruir ele.",
        "",
        "Colete moedas e encontre a cabeca perdida.",
        "",
        "Pressione ESC para voltar"
    ]

    y = 150
    for linha in linhas:
        texto = font.render(linha, True, (255,255,255))
        screen.blit(texto, (WIDTH//2 - texto.get_width()//2, y))
        y += 40

# =========================
# LOOP
# =========================
resetar_jogo()

rodando = True
while rodando:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            rodando = False

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                estado = "menu"

        elif event.type == pygame.MOUSEBUTTONDOWN:
            if estado == "menu":
                if botao_jogar.collidepoint(event.pos):
                    resetar_jogo()
                    estado = "jogo"

                elif botao_opcoes.collidepoint(event.pos):
                    estado = "sobre"

                elif botao_creditos.collidepoint(event.pos):
                    estado = "creditos"

    if estado == "menu":
        desenhar_menu()
    elif estado == "jogo":
        desenhar_jogo()
    elif estado == "creditos":
        desenhar_creditos()
    elif estado == "sobre":
        desenhar_sobre()

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()