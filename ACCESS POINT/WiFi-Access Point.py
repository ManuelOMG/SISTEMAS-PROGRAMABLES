import network
import ubinascii

# Instanciamos y activamos la interfaz de punto de acceso
ap_if = network.WLAN(network.AP_IF)
ap_if.active(True)

# Obtenemos datos de fábrica
essid_fabrica = ap_if.config('essid')
mac_raw = ap_if.config('mac')
mac_legible = ubinascii.hexlify(mac_raw, ':').decode()
print(f"ESSID de fábrica: {essid_fabrica}")
print(f"Dirección MAC: {mac_legible}")

# Configuración personalizada del Punto de Acceso
ap_if.config(
    essid="ESP32-Red",
    password="EquipoDinamita123",
    authmode=3, # Usamos WPA2-PSK por ser más seguro
    max_clients=5,
    channel=6,
    hidden=0
)

# Verificación de la red activa
print("\n--- Red LAN Configurada ---")
print(f"Nombre (SSID): {ap_if.config('essid')}")
print(f"Configuración IP: {ap_if.ifconfig()}") # (IP, Máscara, Puerta de enlace, DNS)

# Para apagar la red
# ap_if.active(False)
# print("Punto de acceso desactivado.")