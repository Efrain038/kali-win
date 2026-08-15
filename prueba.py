import socket

def verificacion_puertos(ip, puerto):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1) # Un poco más de tiempo para leer banners
    
    resultado = s.connect_ex((ip, puerto))
    
    if resultado == 0:
        # 1. Servicio estándar
        try:
            servicio = socket.getservbyport(puerto)
        except OSError:
            servicio = "desconocido"

        # 2. Banner Grabbing (Intentar leer la bienvenida del servicio)
        banner = "Sin banner"
        try:
            s.send(b"\n") # Enviamos un salto de línea para despertar al servicio
            banner = s.recv(1024).decode('utf-8', errors='ignore').strip()
            if not banner: banner = "Sin banner"
        except:
            pass

        # 3. Direcciones de la conexión
        ip_local, port_local = s.getsockname()
        ip_remota, port_remota = s.getpeername()

        print(f"[ + ] Puerto {puerto:5} — ABIERTO ({servicio})")
        if banner != "Sin banner":
            print(f"     |__ Banner: {banner}")
        # Opcional: Mostrar IPs si es relevante
        # print(f"     |__ Conexión: {ip_local}:{port_local} -> {ip_remota}:{port_remota}")
        
    else:
        print(f"[ - ] Puerto {puerto:5} — cerrado")
    
    s.close()
    return resultado == 0

# Uso
verificacion_puertos("scanme.nmap.org", 22)   

for i in range(0,20):
    print(i)
print("--------------------------------")
print(list(range(0,30)))
print("=" * 30)

def funcion(a , b):
    s = 2 + 2
    print(f"El resultado de 2 + 2 es {s}\n")
    n = a + b
    print(f"La suma de {a} y {b} es {n}")
funcion(5, 10)

