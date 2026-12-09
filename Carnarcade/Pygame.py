import pygame
import sys

pygame.init()

# Configurações da tela
WIDTH, HEIGHT = 1920, 1080
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Carnarcade")

clock = pygame.time.Clock()

# Carrega a imagem do menu
menu_img = pygame.image.load("menu.png").convert()
menu_img = pygame.transform.scale(menu_img, (WIDTH, HEIGHT))

# Fontes
font_titulo = pygame.font.SysFont("Arial", 72, bold=True)
font_texto = pygame.font.SysFont("Arial", 40, bold=True)

# Estado atual
estado = "menu"

# Áreas clicáveis dos botões
botao_jogar = pygame.Rect(760, 200, 400, 120)
botao_creditos = pygame.Rect(730, 380, 470, 120)

def desenhar_menu():
    screen.blit(menu_img, (0, 0))

    # Mostrar caixas dos botões para teste
    # pygame.draw.rect(screen, (255, 0, 0), botao_jogar, 3)
    # pygame.draw.rect(screen, (0, 255, 0), botao_creditos, 3)

def desenhar_jogo():
    screen.fill((30, 120, 60))

    titulo = font_titulo.render("JOGO INICIADO", True, (255, 255, 255))
    texto = font_texto.render("Aqui entra o código do seu jogo", True, (255, 255, 255))
    voltar = font_texto.render("Pressione ESC para voltar ao menu", True, (220, 220, 220))

    screen.blit(titulo, (WIDTH // 2 - titulo.get_width() // 2, 300))
    screen.blit(texto, (WIDTH // 2 - texto.get_width() // 2, 430))
    screen.blit(voltar, (WIDTH // 2 - voltar.get_width() // 2, 520))

def desenhar_creditos():
    screen.fill((20, 20, 20))

    titulo = font_titulo.render("CRÉDITOS", True, (255, 255, 255))
    nome = font_texto.render("Pedro Rocha", True, (255, 255, 255))
    voltar = font_texto.render("Pressione ESC para voltar", True, (220, 220, 220))

    screen.blit(titulo, (WIDTH // 2 - titulo.get_width() // 2, 250))
    screen.blit(nome, (WIDTH // 2 - nome.get_width() // 2, 400))
    screen.blit(voltar, (WIDTH // 2 - voltar.get_width() // 2, 550))

rodando = True
while rodando:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            rodando = False

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                estado = "menu"

        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mouse_pos = event.pos

            if estado == "menu":
                if botao_jogar.collidepoint(mouse_pos):
                    estado = "jogo"
                elif botao_creditos.collidepoint(mouse_pos):
                    estado = "creditos"

    if estado == "menu":
        desenhar_menu()
    elif estado == "jogo":
        desenhar_jogo()
    elif estado == "creditos":
        desenhar_creditos()

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()