import network
import utime as time
# Configuración de la interfaz
sta_if = network.WLAN(network.STA_IF)
sta_if.active(True)
# Inicio de la conexión
print("Conectando a la red...")
sta_if.connect('Iphone de Fernando', 'Hola781j')
# Ciclo de espera (Bloqueante para evitar errores)
# Utilizamos isconnected() que devuelve un booleano
while not sta_if.isconnected():
    print(".", end="")
    time.sleep(1)
print("\n¡Conexión establecida!")
# Desempaquetamos la tupla de ifconfig()
ip, netmask, gw, dns = sta_if.ifconfig()
print(f"Dirección IP: {ip}")
print(f"Máscara: {netmask}")
print(f"Puerta de Enlace: {gw}")
print(f"DNS: {dns}")