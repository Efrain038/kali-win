#!/usr/bin/env python3
import socket , os
os.system("clear")
def verificar_puerto(ip, puerto):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)  # espera máximo 1 segundo
    
    resultado = s.connect_ex((ip, puerto))  # 0 = abierto, otro = cerrado
    s.close()
    
    if resultado == 0:
        print(f"[+] Puerto {puerto} — ABIERTO")
    else:
        print(f"[-] Puerto {puerto} — cerrado")

# Pruébalo con tu router
ip = "10.0.0.1"
puertos = [21, 22, 23, 53, 80, 443]

print(f"=== Escaneando {ip} ===")
for puerto in puertos:
    verificar_puerto(ip, puerto)