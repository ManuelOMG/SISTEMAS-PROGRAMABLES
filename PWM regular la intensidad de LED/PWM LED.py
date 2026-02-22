from machine import Pin, PWM
import time

# Configuración de los pines
led_rojo = PWM(Pin(4)) # Representará el parpadeo evidente
led_verde = PWM(Pin(2)) # Representará el umbral de vibración
led_azul = PWM(Pin(18)) # Representará la luz constante (fusión)

# Configuración de Ciclo de Trabajo (Duty Cycle) Usaremos 512 (50%) para que la luz sea clara en todos
for led in [led_rojo, led_verde, led_azul]:
    led.duty(512)

def comparacion_frecuencias():
    print("--- Comparación de Frecuencias en Tiempo Real ---")
    
    # Rojo: 1 Hz - El ojo sigue el encendido/apagado fácilmente
    led_rojo.freq(1)
    print("Rojo: 1 Hz (Parpadeo)")
    
    # Verde: 25 Hz - El límite del cine. Se siente una vibración molesta
    led_verde.freq(25)
    print("Verde: 25 Hz (Vibración/Flicker)")
    
    # Azul: 100 Hz - Supera la Frecuencia Crítica de Fusión
    led_azul.freq(100)
    print("Azul: 100 Hz (Luz constante para el ojo)")

comparacion_frecuencias()