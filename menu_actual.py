import pygame
import sys
import json
from pygame.locals import *
from scapeTheQuest import iniciarScapeTheQuest
"""
from scapeTheQuest import iniciarScapeTheQuest
from ciudad import ciudad
from oceano import oceano 
"""""

# Inicializar Pygame
pygame.init()
pygame.mixer.init()

 # Cargar y reproducir la música de fondo
pygame.mixer.music.load("C:\\Users\\jimen\\OneDrive\\Desktop\\tercer proyecto\\III proyecto\\III proyecto\\musicaFondo.mp3")
pygame.mixer.music.play(-1)  # Reproducir en bucle (-1 significa que se repetirá indefinidamente)
pygame.mixer.music.set_volume(0.3)

# Obtener las dimensiones de la pantalla
infoPantalla = pygame.display.Info()  # Obtiene la información de la pantalla
SCREEN_WIDTH, SCREEN_HEIGHT = infoPantalla.current_w, infoPantalla.current_h  # Ancho y alto de la pantalla

# Establecer el modo de pantalla completa
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.FULLSCREEN)
pygame.display.set_caption("Escape the Quest: Trivia Challenge")

# Colores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 120, 255)
RED = (255, 0, 0)  # Color rojo para el texto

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
    return nombre  # Devuelve el nombre guardado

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
                    pantalla_bienvenida(nombre_usuario)  # Cambia a la pantalla de bienvenida
                    input_active = False  # Cerrar pantalla de registro después de guardar el nombre
                elif event.key == K_BACKSPACE:
                    user_text = user_text[:-1]
                else:
                    user_text += event.unicode

        # Visualización de la pantalla de registro
        fondo_resized = pygame.transform.scale(fondo, (SCREEN_WIDTH, SCREEN_HEIGHT))  # Redimensionar el fondo
        screen.blit(fondo_resized, (0, 0))  # Dibuja el fondo en la pantalla de registro
        texto_ingresa_nombre = input_font.render("Ingresa tu nombre:", True, RED)  # Cambiar color a rojo
        screen.blit(texto_ingresa_nombre, (SCREEN_WIDTH // 2 - texto_ingresa_nombre.get_width() // 2, SCREEN_HEIGHT // 3))

        # Mostrar texto ingresado
        texto_usuario = input_font.render(user_text, True, RED)  # Cambiar color a rojo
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
                    print("Seleccionaste Bosque")  # Aquí puedes agregar la lógica para el bosque
                    iniciarScapeTheQuest()
                elif boton_montana.collidepoint(mouse_x, mouse_y):
                    print("Seleccionaste Montaña")  # Aquí puedes agregar la lógica para la montaña
                elif boton_oceano.collidepoint(mouse_x, mouse_y):
                    print("Seleccionaste Océano")  # Aquí puedes agregar la lógica para el océano
                    #oceano()
                elif boton_ciudad.collidepoint(mouse_x, mouse_y):
                    print("Seleccionaste Ciudad")
                   # ciudad() # Aquí puedes agregar la lógica para la ciudad
                elif boton_cerrar.collidepoint(mouse_x, mouse_y):
                    pygame.quit()
                    sys.exit()  # Cierra el juego si se hace clic en la X

        # Visualización de la pantalla de bienvenida
        fondo_resized = pygame.transform.scale(fondo, (SCREEN_WIDTH, SCREEN_HEIGHT))  # Redimensionar el fondo
        screen.blit(fondo_resized, (0, 0))  # Dibuja el fondo en la pantalla de bienvenida
        texto_bienvenida = font.render(f"Bienvenido, {usuario}!", True, RED)  # Texto de bienvenida en rojo
        screen.blit(texto_bienvenida, (SCREEN_WIDTH // 2 - texto_bienvenida.get_width() // 2, SCREEN_HEIGHT // 3))

        # Dibujar botones
        boton_bosque = pygame.Rect(SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2 - 80, 300, 50)
        boton_montana = pygame.Rect(SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2 - 20, 300, 50)
        boton_oceano = pygame.Rect(SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2 + 40, 300, 50)
        boton_ciudad = pygame.Rect(SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2 + 100, 300, 50)

        # Dibujar botón de cerrar
        boton_cerrar = pygame.Rect(SCREEN_WIDTH - 50, 10, 40, 40)  # Rectángulo para la X
        pygame.draw.rect(screen, RED, boton_cerrar)  # Dibuja el fondo de la X

        # Dibujar la X
        texto_cerrar = font.render("X", True, WHITE)  # Texto de la X en blanco
        screen.blit(texto_cerrar, (boton_cerrar.x + 10, boton_cerrar.y + 5))  # Posiciona la X en el rectángulo

        # Dibujar botones
        pygame.draw.rect(screen, BLUE, boton_bosque)
        pygame.draw.rect(screen, BLUE, boton_montana)
        pygame.draw.rect(screen, BLUE, boton_oceano)
        pygame.draw.rect(screen, BLUE, boton_ciudad)

        # Texto de los botones
        texto_bosque = font.render("Bosque", True, WHITE)
        texto_montana = font.render("Montaña", True, WHITE)
        texto_oceano = font.render("Océano", True, WHITE)
        texto_ciudad = font.render("Ciudad", True, WHITE)

        screen.blit(texto_bosque, (boton_bosque.x + boton_bosque.width // 2 - texto_bosque.get_width() // 2,
                                    boton_bosque.y + boton_bosque.height // 2 - texto_bosque.get_height() // 2))
        screen.blit(texto_montana, (boton_montana.x + boton_montana.width // 2 - texto_montana.get_width() // 2,
                                    boton_montana.y + boton_montana.height // 2 - texto_montana.get_height() // 2))
        screen.blit(texto_oceano, (boton_oceano.x + boton_oceano.width // 2 - texto_oceano.get_width() // 2,
                                    boton_oceano.y + boton_oceano.height // 2 - texto_oceano.get_height() // 2))
        screen.blit(texto_ciudad, (boton_ciudad.x + boton_ciudad.width // 2 - texto_ciudad.get_width() // 2,
                                    boton_ciudad.y + boton_ciudad.height // 2 - texto_ciudad.get_height() // 2))

        pygame.display.flip()

# Función para iniciar el juego
def iniciar_juego(usuario):
    global screen, fondo  # Hacer que el fondo sea accesible aquí
    jugando = True
    puntaje = 0

    while jugando:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # Lógica del juego (ejemplo simple)
        fondo_resized = pygame.transform.scale(fondo, (SCREEN_WIDTH, SCREEN_HEIGHT))  # Redimensionar el fondo
        screen.blit(fondo_resized, (0, 0))  # Dibuja el fondo en la pantalla del juego
        texto_puntaje = font.render(f"Puntaje: {puntaje}", True, RED)  # Mostrar puntaje en rojo
        screen.blit(texto_puntaje, (10, 10))  # Posición del puntaje en la pantalla

        # Aquí puedes añadir más lógica del juego

        pygame.display.flip()

# Función principal para el menú
def menu_principal():
    global screen, fondo  # Hacer que el fondo sea accesible aquí
    jugando = True
    while jugando:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == MOUSEBUTTONDOWN:
                mouse_x, mouse_y = event.pos
                if boton_jugar.collidepoint(mouse_x, mouse_y):
                    pantalla_registro()

        # Dibujar el menú
        fondo_resized = pygame.transform.scale(fondo, (SCREEN_WIDTH, SCREEN_HEIGHT))  # Redimensionar el fondo
        screen.blit(fondo_resized, (0, 0))  # Dibuja el fondo en el menú principal

        # Dibujar botón de jugar
        boton_jugar = pygame.Rect(SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2, 200, 50)
        pygame.draw.rect(screen, BLUE, boton_jugar)
        texto_jugar = font.render("Jugar", True, WHITE)
        screen.blit(texto_jugar, (boton_jugar.x + boton_jugar.width // 2 - texto_jugar.get_width() // 2,
                                   boton_jugar.y + boton_jugar.height // 2 - texto_jugar.get_height() // 2))

        pygame.display.flip()

# Ejecutar el menú principal
menu_principal()
