#!/usr/bin/env python3

# Importaciones
import socket , os
os.system("clear")

# Conexion
def verificacion_puertos(ip,puertos):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)
    resultado = s.connect_ex((ip, puertos))
    s.close()
    if resultado == 0:
        # Intenta identificar el servicio
        try:
            servicio = socket.getservbyport(puertos)
        except:
            servicio = "desconocido"

        print(f"[ + ] Puerto {puertos:5} — ABIERTO  ({servicio})")
    else:
        print(f"[ - ] Puerto {puertos:5} — cerrado")

    return resultado == 0

# Variables
ip = "10.0.0.1"
rango_de_puertos = list(range(1,500))
puertos_abiertos = []

# Llamos a la funcion y almacenamos los puertos abiertos
print(f"=== Escaneando puertos de {ip} ===\n")
print("=== Detalles ===\n")
for puerto in rango_de_puertos:
    if verificacion_puertos(ip,puerto):
        puertos_abiertos.append(puerto)

print(f"-" * 60, "\n" )

# Pintamos unicamente los puertos abiertos
if puertos_abiertos:
    for x in puertos_abiertos:
        print(f"[ + ] Puerto {x} — ABIERTO")
else:
    print("\n No se encontraron puertos abiertos en el rango especificado.")
print(f"\n","-" * 60 )









# Integracion 1.
#  def verificacion_puertos(ip, puerto):
#      s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#      s.settimeout(0.5) # Tiempo de espera reducido para mayor velocidad
#      resultado = s.connect_ex((ip, puerto))
#      s.close()
#      return resultado == 0
#  
#  ip = "10.0.0.1"
#  rango_puertos = range(1, 500) # Se suele empezar desde el 1
#  
#  print(f"=== Escaneando puertos de {ip} ===")
#  print("Escaneo en progreso, por favor espere...\n")
#  
#  puertos_abiertos = []
#  
#  # 1. Fase de Escaneo (Silenciosa o con indicador de progreso)
#  for puerto in rango_puertos:
#      if verificacion_puertos(ip, puerto):
#          puertos_abiertos.append(puerto)
#  
#  # 2. Fase de Resultados (Abajo del todo)
#  print("=" * 30)
#  print("RESULTADOS DEL ESCANEO")
#  print("=" * 30)
#  
#  if puertos_abiertos:
#      for p in puertos_abiertos:
#          print(f"[ + ] Puerto {p} — ABIERTO")
#  else:
#      print("No se encontraron puertos abiertos en el rango especificado.")
#  
#  print("=" * 30)   


# Integracion 2.
# 
#  def verificacion_puertos(ip, puertos):
#      s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#      s.settimeout(0.5)
#      resultado = s.connect_ex((ip, puertos))
#      s.close()
#  
#      if resultado == 0:
#          # Intenta identificar el servicio
#          try:
#              servicio = socket.getservbyport(puertos)
#          except:
#              servicio = "desconocido"
#  
#          print(f"[ + ] Puerto {puertos:5} — ABIERTO  ({servicio})")
#      else:
#          print(f"[ - ] Puerto {puertos:5} — cerrado")
#  
#      return resultado == 0
#    





