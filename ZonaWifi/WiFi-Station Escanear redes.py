import network
import utime as tiempo # Usamos utime para MicroPython

def escanear_redes():
    """
    Escanea las redes Wi-Fi disponibles y muestra información detallada.
    Retorna una lista con los nombres (SSIDs) encontrados.
    """
    # Configuración de la interfaz en modo estación
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True) # Activa el Wi-Fi

    print("Buscando redes inalámbricas...")
    # Realiza el escaneo: (ssid, bssid, canal, rssi, seguridad, oculta)
    lista_redes = wlan.scan()
    
    redes_encontradas = []
    # Diccionario de tipos de seguridad
    tipos_seguridad = {
        0: 'Abierta',
        1: 'WEP',
        2: 'WPA-PSK',
        3: 'WPA2-PSK',
        4: 'WPA/WPA2-PSK',
        5: 'WPA3'
    }

    print(f"\nSe detectaron {len(lista_redes)} redes:\n")
    # Encabezado de la tabla
    print(f"{'No.':<4} | {'Nombre (SSID)':<20} | {'Canal':<6} | {'Señal':<8} | {'Seguridad'}")
    print("-" * 70)
    
    for indice, red in enumerate(lista_redes):
        # Decodificación del nombre de la red
        nombre = red[0].decode('utf-8') if red[0] else "Red Oculta"
        # Formateo de la dirección MAC
        mac = ':'.join(['%02x' % b for b in red[1]])
        canal = red[2]
        potencia = red[3] # Valor RSSI en dBm
        id_seguridad = red[4]

        # Traducción del modo de seguridad
        seguridad = tipos_seguridad.get(id_seguridad, "Desconocida")

        # Impresión alineada para Thonny
        print(f"{indice + 1:<4} | {nombre:<20.20} | {canal:<6} | {potencia:<4} dBm | {seguridad}")
        redes_encontradas.append(nombre)
        
    return redes_encontradas

# Ejecución del método
mis_redes = escanear_redes()

if mis_redes:
    # Pedimos al usuario que elija un número de la lista
    opcion = int(input("\nEscribe el número de la red a la que te quieres conectar: "))

    # Obtenemos el nombre real usando el índice (ajustado a -1)
    red_elegida = mis_redes[opcion - 1]
    password = input(f"Introduce la clave para {red_elegida}: ")
    wlan = network.WLAN(network.STA_IF)
    wlan.connect(red_elegida, password)
    print(f"Intentando conectar a {red_elegida}...")

    # Esperamos un momento para ver si funcionó
    intentos = 0
    while not wlan.isconnected() and intentos < 10:
        print(".", end="")
        tiempo.sleep(1)
        intentos += 1

    if wlan.isconnected():
        print(f"\n¡Éxito! IP: {wlan.ifconfig()[0]}")
    else:
        print("\nNo se pudo conectar. Revisa tu clave.")