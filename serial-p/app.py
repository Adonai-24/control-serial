'''
@Author                : adolnb<loro.lorenzonunez@gmail.com>
@CreatedDate           : 2025-11-14 19:52:07
@LastEditors           : adolnb<loro.lorenzonunez@gmail.com>
@LastEditDate          : 2025-11-14 19:52:07
@FilePath              : app.py
@CopyRight             : © 2025 Adonai LN - B0MB0
'''

import serial
import serial.tools.list_ports
import pygame
import sys
import time

# --- Buscar automáticamente el puerto del ESP32 ---
def find_esp32_port():
    ports = serial.tools.list_ports.comports()
    for port in ports:
         if ("USB" in port.description 
            or "Silicon Labs" in port.description
            or "CP210" in port.description
            or "CH340" in port.description
            or "UART" in port.description
            or "COM" in port.device):
            print(f"Encontrado ESP32 en: {port.device}")
            return port.device
    print(" No se encontró automáticamente el ESP32.")
    print("Conecta el ESP32 y revisa con: ls /dev/tty.*") # Aqui puerto COM para Windows
    sys.exit(1)

port_name = find_esp32_port()

# --- Configurar conexión serial ---
ser = serial.Serial(port_name, 115200, timeout=0.1)
time.sleep(2)  # pequeña pausa para estabilizar conexión

# --- Inicializar juego ---
pygame.init()
WIDTH, HEIGHT = 400, 300
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Juego de salto con ESP32 TouchPad")
clock = pygame.time.Clock()

# --- Variables del personaje ---
player = pygame.Rect(50, HEIGHT - 50, 30, 30)
velocity_y = 0
gravity = 1
jump_strength = -15
is_jumping = False

# --- Bucle principal ---
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            ser.close()
            pygame.quit()
            sys.exit()

    # --- Leer señal del ESP32 ---
    try:
        line = ser.readline().decode().strip()
        if line == "TOUCH" and not is_jumping:
            velocity_y = jump_strength
            is_jumping = True
            print(" Salto detectado")
    except Exception as e:
        print(f"Error leyendo serial: {e}")

    # --- Física del salto ---
    velocity_y += gravity
    player.y += velocity_y
    if player.y >= HEIGHT - 50:
        player.y = HEIGHT - 50
        velocity_y = 0
        is_jumping = False

    # --- Dibujar en pantalla ---
    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, (0, 200, 255), player)
    pygame.display.flip()
    clock.tick(60)