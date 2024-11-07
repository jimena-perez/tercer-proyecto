import pygame
import sys
import json
from pygame.locals import *
from scapeTheQuest import iniciarScapeTheQuest
from ciudad import ciudad
from oceano import oceano

# Inicializar Pygame
pygame.init()
pygame.mixer.init()

# Cargar y reproducir la música de fondo
pygame.mixer.music.load("C:\\Users\\jimen\\OneDrive\\Desktop\\tercer proyecto\\III proyecto\\III proyecto\\musicaFondo.mp3")
pygame.mixer.music.play(-1)  # Reproducir en bucle
pygame.mixer.music.set_volume(0.3)

# Obtener las dimensiones de la pantalla
infoPantalla = pygame.display.Info()
SCREEN_WIDTH, SCREEN_HEIGHT = infoPantalla.current_w, infoPantalla.current_h

# Establecer el modo de pantalla completa
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.FULLSCREEN)
pygame.display.set_caption("Escape the Quest: Trivia Challenge")

# Colores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 120, 255)
RED = (255, 0, 0)

# Fuente
font = pygame.font.Font(None, 50)
input_font = pygame.font.Font(None, 35)

# Cargar la imagen de fondo
fondo = pygame.image.load("C:\\Users\\jimen\\OneDrive\\Desktop\\tercer proyecto\\menu.py\\fondo.jpg")

# Función para guardar el nombre de usuario en un archivo JSON
def guardar_usuario(nombre):
    user_data = {"username": nombre}
    with open(f"{nombre}.json", "w") as json_file:
        json.dump(user_data, json_file)
    print(f"Usuario {nombre} guardado en {nombre}.json")
    return nombre

# Pantalla de entrada de nombre
def pantalla_registro():
    input_active = True
    user_text = ""

    while input_active:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == KEYDOWN:
                if event.key == K_RETURN:
                    nombre_usuario = guardar_usuario(user_text)
                    pantalla_bienvenida(nombre_usuario)
                    input_active = False
                elif event.key == K_BACKSPACE:
                    user_text = user_text[:-1]
                else:
                    user_text += event.unicode

        fondo_resized = pygame.transform.scale(fondo, (SCREEN_WIDTH, SCREEN_HEIGHT))
        screen.blit(fondo_resized, (0, 0))
        texto_ingresa_nombre = input_font.render("Ingresa tu nombre:", True, RED)
        screen.blit(texto_ingresa_nombre, (SCREEN_WIDTH // 2 - texto_ingresa_nombre.get_width() // 2, SCREEN_HEIGHT // 3))

        texto_usuario = input_font.render(user_text, True, RED)
        screen.blit(texto_usuario, (SCREEN_WIDTH // 2 - texto_usuario.get_width() // 2, SCREEN_HEIGHT // 2))
        pygame.display.flip()

# Pantalla de bienvenida
def pantalla_bienvenida(usuario):
    input_active = True

    while input_active:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == MOUSEBUTTONDOWN:
                mouse_x, mouse_y = event.pos
                if boton_bosque.collidepoint(mouse_x, mouse_y):
                    print("Seleccionaste Bosque")
                    iniciarScapeTheQuest()
                elif boton_montana.collidepoint(mouse_x, mouse_y):
                    print("Seleccionaste Montaña")
                elif boton_oceano.collidepoint(mouse_x, mouse_y):
                    print("Seleccionaste Océano")
                    oceano()
                elif boton_ciudad.collidepoint(mouse_x, mouse_y):
                    print("Seleccionaste Ciudad")
                    ciudad()
                elif boton_cerrar.collidepoint(mouse_x, mouse_y):
                    pygame.quit()
                    sys.exit()

        fondo_resized = pygame.transform.scale(fondo, (SCREEN_WIDTH, SCREEN_HEIGHT))
        screen.blit(fondo_resized, (0, 0))
        texto_bienvenida = font.render(f"Bienvenido, {usuario}!", True, RED)
        screen.blit(texto_bienvenida, (SCREEN_WIDTH // 2 - texto_bienvenida.get_width() // 2, SCREEN_HEIGHT // 3))

        boton_bosque = pygame.Rect(SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2 - 80, 300, 50)
        boton_montana = pygame.Rect(SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2 - 20, 300, 50)
        boton_oceano = pygame.Rect(SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2 + 40, 300, 50)
        boton_ciudad = pygame.Rect(SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2 + 100, 300, 50)
        boton_cerrar = pygame.Rect(SCREEN_WIDTH - 50, 10, 40, 40)

        pygame.draw.rect(screen, BLUE, boton_bosque)
        pygame.draw.rect(screen, BLUE, boton_montana)
        pygame.draw.rect(screen, BLUE, boton_oceano)
        pygame.draw.rect(screen, BLUE, boton_ciudad)
        pygame.draw.rect(screen, RED, boton_cerrar)

        texto_bosque = font.render("Bosque", True, WHITE)
        texto_montana = font.render("Montaña", True, WHITE)
        texto_oceano = font.render("Océano", True, WHITE)
        texto_ciudad = font.render("Ciudad", True, WHITE)
        texto_cerrar = font.render("X", True, WHITE)

        screen.blit(texto_bosque, (boton_bosque.x + boton_bosque.width // 2 - texto_bosque.get_width() // 2,
                                   boton_bosque.y + boton_bosque.height // 2 - texto_bosque.get_height() // 2))
        screen.blit(texto_montana, (boton_montana.x + boton_montana.width // 2 - texto_montana.get_width() // 2,
                                    boton_montana.y + boton_montana.height // 2 - texto_montana.get_height() // 2))
        screen.blit(texto_oceano, (boton_oceano.x + boton_oceano.width // 2 - texto_oceano.get_width() // 2,
                                   boton_oceano.y + boton_oceano.height // 2 - texto_oceano.get_height() // 2))
        screen.blit(texto_ciudad, (boton_ciudad.x + boton_ciudad.width // 2 - texto_ciudad.get_width() // 2,
                                   boton_ciudad.y + boton_ciudad.height // 2 - texto_ciudad.get_height() // 2))
        screen.blit(texto_cerrar, (boton_cerrar.x + 10, boton_cerrar.y + 5))

        pygame.display.flip()

# Función principal para el menú
def menu_principal():
    jugando = True
    boton_jugar = pygame.Rect(SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2, 200, 50)

    while jugando:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == MOUSEBUTTONDOWN:
                mouse_x, mouse_y = event.pos
                if boton_jugar.collidepoint(mouse_x, mouse_y):
                    pantalla_registro()

        fondo_resized = pygame.transform.scale(fondo, (SCREEN_WIDTH, SCREEN_HEIGHT))
        screen.blit(fondo_resized, (0, 0))

        pygame.draw.rect(screen, BLUE, boton_jugar)
        texto_jugar = font.render("Jugar", True, WHITE)
        screen.blit(texto_jugar, (boton_jugar.x + boton_jugar.width // 2 - texto_jugar.get_width() // 2,
                                  boton_jugar.y + boton_jugar.height // 2 - texto_jugar.get_height() // 2))

        pygame.display.flip()

# Ejecutar el menú principal
menu_principal()
