#!/usr/bin/env python3
import socket, os
os.system("clear")

def analisis_puertos(ip, puertos):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)
    resultado = s.connect_ex((ip, puertos))
    s.close()

    if resultado == 0:
        try:
            servicio = socket.getservbyport(puertos)
        except:
            servicio = "desconocido"

        print(f"[ + ] Puerto {puertos:5} — ABIERTO  ({servicio})")
        # Retorna un diccionario con toda la info
        return {"puerto": puertos, "servicio": servicio}
    else:
        print(f"[ - ] Puerto {puertos:5} — cerrado")
        return None  # No abierto = nada

# Variables
ip = "10.0.0.1"
rango_de_puertos = range(1, 100)
puertos_abiertos = []

print(f"=== Escaneando {ip} ===\n")
print("=== Detalles ===\n")

for puerto in rango_de_puertos:
    resultado = analisis_puertos(ip, puerto)
    if resultado:  # Si no es None, lo guardamos
        puertos_abiertos.append(resultado)

# Resumen — ya tiene todo, no repite trabajo
print("\n" + "=" * 60)
print("=== Resumen — Puertos Abiertos ===\n")

if puertos_abiertos:
    for x in puertos_abiertos:
        print(f"[ + ] Puerto {x['puerto']:5} — ABIERTO  ({x['servicio']})")
else:
    print("No se encontraron puertos abiertos.")

print("=" * 60)


