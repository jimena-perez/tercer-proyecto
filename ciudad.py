import pygame
import threading
import time

def ciudad():
    # Inicializar Pygame
    pygame.init()
    pygame.mixer.init()  # Inicializar el mezclador de sonidos

    # Cargar y reproducir la música de fondo
    pygame.mixer.music.load(r"C:\Users\jimen\OneDrive\Desktop\tercer proyecto\III proyecto\III proyecto\musicaFondo.mp3")
    pygame.mixer.music.play(-1)  # Reproducir en bucle (-1 significa que se repetirá indefinidamente)
    pygame.mixer.music.set_volume(0.3)

    # Configuración de la pantalla
    screen_info = pygame.display.Info()
    screen_width = screen_info.current_w  # ancho de la pantalla
    screen_height = screen_info.current_h  # alto de la pantalla
    screen = pygame.display.set_mode((screen_width, screen_height), pygame.FULLSCREEN)

    # Cargar la imagen del ícono
    icon = pygame.image.load(r"C:\Users\jimen\OneDrive\Desktop\tercer proyecto\III proyecto\III proyecto\conejo.ico")
    pygame.display.set_icon(icon)

    pygame.display.set_caption("Escape The Quest")  # Título de la ventana

    # Cargar la imagen que se va a mover
    image_jugador = pygame.image.load(r"C:\Users\jimen\OneDrive\Desktop\tercer proyecto\III proyecto\III proyecto\conejo.png")
    image_jugador_rect = image_jugador.get_rect()
    image_jugador_rect.topleft = (screen_width // 2, screen_height // 2)  # Posición inicial en el centro

    # Colores
    WHITE = (255, 255, 255)
    RED = (255, 0, 0)

    # Cargar la imagen del obstáculo
    image = pygame.image.load(r"C:\Users\jimen\OneDrive\Desktop\tercer proyecto\ciudad.py\edificio.jpg")
    image_rect = image.get_rect()
    image_rect.y = screen_height // 2 - image_rect.height // 2  # Centrar verticalmente

    # Variables de movimiento
    move_speed = 5  # Velocidad de movimiento en píxeles
    moving_right = True  # Dirección inicial del obstáculo
    pause = False  # Pone pausa al juego

    # Función para mover la imagen del obstáculo
    def move_image():
        nonlocal moving_right, image_rect, pause
        while True:
            if not pause:
                if moving_right:
                    image_rect.x += move_speed
                    if image_rect.right >= screen_width:
                        moving_right = False
                else:
                    image_rect.x -= move_speed
                    if image_rect.left <= 0:
                        moving_right = True
            time.sleep(0.02)  # Controlar la velocidad de actualización

    # Crear y comenzar el hilo para mover la imagen del obstáculo
    move_thread = threading.Thread(target=move_image)
    move_thread.daemon = True  # Hilo en modo demonio para que se cierre con el programa
    move_thread.start()

    # Bucle principal de Pygame
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                if event.key == pygame.K_p:  # Pausar el movimiento de los obstáculos
                    pause = not pause
                    pygame.mixer.music.set_volume(0.1 if pause else 0.3)

        # Obtener el estado de todas las teclas
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            image_jugador_rect.x -= move_speed  # Mover hacia la izquierda
        if keys[pygame.K_RIGHT]:
            image_jugador_rect.x += move_speed  # Mover hacia la derecha
        if keys[pygame.K_UP]:
            image_jugador_rect.y -= move_speed  # Mover hacia arriba
        if keys[pygame.K_DOWN]:
            image_jugador_rect.y += move_speed  # Mover hacia abajo

        # Evitar que la imagen salga de la pantalla
        image_jugador_rect.clamp_ip(screen.get_rect())

        # Comprobar colisiones
        if image_rect.colliderect(image_jugador_rect):
            screen.fill(RED)  # Color de fondo en caso de colisión
        else:
            screen.fill(WHITE)  # Color de fondo normal

        # Dibujar las imágenes en la nueva posición
        screen.blit(image, image_rect)
        screen.blit(image_jugador, image_jugador_rect)

        # Actualizar la pantalla
        pygame.display.flip()

        # Controlar el framerate
        pygame.time.Clock().tick(60)

    # Salir de Pygame
    pygame.quit()

# Llamar a la función ciudad
ciudad()
