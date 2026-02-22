import utime as time
from machine import Pin

# Configuración de los pines de salida
led2 = Pin(2, Pin.OUT)  # LED en GPIO_02 (200 ms)
led4 = Pin(4, Pin.OUT)  # LED en GPIO_04 (500 ms)

# Inicializamos los cronómetros internos con los ticks actuales
ultimo_check_2 = time.ticks_ms()
ultimo_check_4 = time.ticks_ms()

print("Iniciando parpadeo dual independiente...")

while True:
    # Capturamos el tiempo actual en este ciclo
    ahora = time.ticks_ms()
    
    # Control del LED en GPIO_02 (Cada 200 ms)
    if time.ticks_diff(ahora, ultimo_check_2) >= 200:
        # Cambia el estado (si está ON pasa a OFF y viceversa)
        led2.value(not led2.value()) 
        # Actualizamos el cronómetro para el LED 2
        ultimo_check_2 = ahora 

    # Control del LED en GPIO_04 (Cada 500 ms)
    if time.ticks_diff(ahora, ultimo_check_4) >= 500:
        # Cambia el estado
        led4.value(not led4.value()) 
        # Actualizamos el cronómetro para el LED 4
        ultimo_check_4 = ahora