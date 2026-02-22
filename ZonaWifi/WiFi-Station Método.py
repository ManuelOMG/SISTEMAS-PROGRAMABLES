# FUNCIÓN PARA ESTABLECER LA CONEXIÓN WIFI (STATION)
import network
import utime as time # Para gestionar el tiempo de espera y pausas

def haz_conexion(ssid, password):
    wlan = network.WLAN(network.STA_IF) # Instancia la interfaz en modo Station
    wlan.active(True) # Activa la radio WiFi del chip

    if not wlan.isconnected(): # Verifica si ya está conectado para no repetir el proceso
        print(f"Conectando a la red '{ssid}'...")
        wlan.connect(ssid, password) # Intenta la conexión con el AP

    # Implementación de un TIMEOUT (Tiempo límite)
    # Esto evita que el ESP32 se quede bloqueado en un bucle infinito
    intentos = 0
    while not wlan.isconnected() and intentos < 20: # Límite de 20 segundos
        print(".", end="") # Feedback visual en el Shell de Thonny
        time.sleep(1) # Pausa de 1 segundo entre verificaciones
        intentos += 1
        
    # FUNCIÓN PARA ESTABLECER LA CONEXIÓN WIFI (STATION)
    if wlan.isconnected():
        # Extraemos la configuración de red (Tupla de 4 elementos)
        ip, netmask, gw, dns = wlan.ifconfig()
        print("\n¡Conexión exitosa!")
        print(f"Dirección IP: {ip}")
        print(f"Máscara: {netmask}")
        print(f"Puerta Enlace: {gw}")
        print(f"Servidor DNS: {dns}")
    else:
        print("\n Error: No se pudo establecer la conexión (revisa el SSID o la clave).")
        wlan.active(False) # Desactiva la interfaz para ahorrar energía si falla

# Llamada a la función con tus datos
haz_conexion('Iphone de Fernando', 'Hola781j')