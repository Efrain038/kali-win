# 🔌 Módulo `socket` en Python — Guía Completa para Ciberseguridad

> **Nivel:** Principiante → Intermedio  
> **Requisitos:** Python 3.x · Conocimientos básicos de redes (IP, puertos, TCP/UDP)  
> **Módulo:** `socket` — incluido en Python, no requiere instalación

---

## 📚 Tabla de Contenidos

1. [¿Qué es un Socket?](#1-qué-es-un-socket)
2. [Anatomía de un Socket](#2-anatomía-de-un-socket)
3. [Parámetros de `socket.socket()`](#3-parámetros-de-socketsocket)
4. [Métodos esenciales](#4-métodos-esenciales)
5. [Funciones útiles del módulo](#5-funciones-útiles-del-módulo)
6. [Ejemplos básicos — de menor a mayor complejidad](#6-ejemplos-básicos)
7. [Escáner de puertos con Banner Grabbing](#7-escáner-completo-con-banner-grabbing)
8. [Errores comunes y cómo manejarlos](#8-errores-comunes)
9. [Conceptos de scope y buenas prácticas](#9-buenas-prácticas)
10. [Glosario rápido](#10-glosario)

---

## 1. ¿Qué es un Socket?

Un **socket** es un canal de comunicación entre dos máquinas a través de una red.  
Piensa en él como un **teléfono**: primero marcas el número (IP + puerto), luego hablas (envías/recibes datos) y finalmente cuelgas (cierras la conexión).

```
Tu Kali (cliente)              Servidor (10.0.0.1)
      │                               │
      │──── socket.connect() ────────▶│  Marcar
      │                               │
      │──── socket.send() ───────────▶│  Hablar
      │◀─── socket.recv() ────────────│
      │                               │
      │──── socket.close() ──────────▶│  Colgar
```

En ciberseguridad los sockets se usan para:
- 🔍 **Escanear puertos** — saber qué servicios están corriendo
- 🏷️ **Banner grabbing** — identificar versiones de software para buscar vulnerabilidades
- 🔨 **Fuerza bruta** — probar credenciales automáticamente
- 🎭 **Crear servidores falsos** (honeypots) — atrapar atacantes

---

## 2. Anatomía de un Socket

```python
import socket

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#   └─────────┘  └─────────────┘  └────────────────┘
#   El objeto    Familia de red    Tipo de socket
```

Todo socket tiene **3 partes** que debes entender:

| Parte | Qué define | Opciones principales |
|-------|-----------|---------------------|
| **Familia** | Qué tipo de dirección usas | `AF_INET` (IPv4), `AF_INET6` (IPv6) |
| **Tipo** | Cómo viajan los datos | `SOCK_STREAM` (TCP), `SOCK_DGRAM` (UDP) |
| **Protocolo** | Opcional, casi siempre `0` | Se auto-detecta según familia y tipo |

---

## 3. Parámetros de `socket.socket()`

### 3.1 Familia de red — 1er parámetro

```python
socket.AF_INET    # IPv4 — el más común. Direcciones tipo "192.168.1.1"
socket.AF_INET6   # IPv6 — el futuro. Direcciones tipo "2001:db8::1"
socket.AF_UNIX    # Comunicación local entre procesos (solo Linux/Mac)
```

> 💡 **Regla:** Para ciberseguridad usarás `AF_INET` el 95% del tiempo.

---

### 3.2 Tipo de socket — 2do parámetro

```python
socket.SOCK_STREAM   # TCP — conexión confiable, verifica que los datos lleguen
socket.SOCK_DGRAM    # UDP — sin conexión, más rápido pero sin garantías
socket.SOCK_RAW      # Paquetes crudos — control total, requiere root
```

**¿Cuándo usar cada uno?**

| Tipo | Protocolo | Usar cuando... | Ejemplo en ciber |
|------|-----------|---------------|-----------------|
| `SOCK_STREAM` | TCP | Necesitas confiabilidad | Port scanner, banner grabbing |
| `SOCK_DGRAM` | UDP | Necesitas velocidad | Escaneo UDP, DNS queries |
| `SOCK_RAW` | Raw | Necesitas control total | Packet crafting, sniffing |

---

## 4. Métodos Esenciales

### 4.1 `connect()` vs `connect_ex()`

```python
# connect() — lanza una EXCEPCIÓN si falla
try:
    s.connect(("10.0.0.1", 80))
    print("Conectado")
except ConnectionRefusedError:
    print("Puerto cerrado")

# connect_ex() — devuelve un NÚMERO (0 = éxito, otro = error)
resultado = s.connect_ex(("10.0.0.1", 80))
if resultado == 0:
    print("Puerto abierto")
else:
    print(f"Cerrado — código de error: {resultado}")
```

> 💡 **En port scanners usa `connect_ex()`** — es más limpio y no necesitas try/except para cada puerto.

---

### 4.2 `settimeout(segundos)`

```python
s.settimeout(1)    # Espera máximo 1 segundo
s.settimeout(0.5)  # Espera máximo 0.5 segundos (más rápido)
s.settimeout(None) # Espera indefinidamente (sin timeout)
```

**¿Por qué importa en ciberseguridad?**

Sin timeout, si un puerto está filtrado por un firewall tu script se congela para siempre esperando respuesta.  
Con timeout, después de X segundos asume que está filtrado y sigue.

```
Sin timeout:  puerto filtrado → espera... espera... espera... 💀
Con timeout:  puerto filtrado → espera 0.5s → sigue → ✅
```

---

### 4.3 `send()` y `recv()`

```python
# Enviar datos — siempre bytes (b""), no strings
s.send(b"GET / HTTP/1.0\r\n\r\n")   # Petición HTTP manual
s.send(b"\n")                        # Salto de línea para "despertar" servicios

# Recibir datos — especificas cuántos bytes máximo leer
datos = s.recv(1024)    # Lee hasta 1024 bytes
datos = s.recv(4096)    # Lee hasta 4096 bytes

# Convertir bytes a texto legible
texto = datos.decode("utf-8", errors="ignore")
#                    └──────┘  └────────────┘
#                    Encoding  Si hay bytes raros, ignóralos
```

> ⚠️ **Importante:** `send()` siempre recibe bytes (`b"texto"`), no strings (`"texto"`).

---

### 4.4 `bind()`, `listen()`, `accept()` — Para crear servidores

```python
# Esto es para cuando TÚ eres el servidor (más adelante)
s.bind(("0.0.0.0", 9999))  # Escucha en todas las IPs, puerto 9999
s.listen(5)                 # Acepta hasta 5 conexiones en cola
conn, addr = s.accept()     # Espera y acepta una conexión entrante
```

---

### 4.5 `close()`

```python
s.close()  # Siempre cierra el socket cuando terminas
```

O mejor aún, usa `with` para que se cierre automáticamente:

```python
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.settimeout(1)
    resultado = s.connect_ex(("10.0.0.1", 80))
# Al salir del with, s.close() se llama automáticamente ✅
```

---

## 5. Funciones Útiles del Módulo

```python
# Resolver nombre de dominio a IP
ip = socket.gethostbyname("google.com")
print(ip)  # "142.250.x.x"

# Obtener nombre del servicio por número de puerto
servicio = socket.getservbyport(80)
print(servicio)  # "http"

servicio = socket.getservbyport(22)
print(servicio)  # "ssh"

# Obtener tu propio hostname
mi_hostname = socket.gethostname()

# Obtener tu propia IP
mi_ip = socket.gethostbyname(socket.gethostname())

# Convertir IP a formato de red y viceversa (avanzado)
en_red = socket.inet_aton("192.168.1.1")   # IP → bytes
normal = socket.inet_ntoa(en_red)           # bytes → IP
```

---

## 6. Ejemplos Básicos

### 📌 Ejemplo 1 — El más simple: ¿está abierto?

```python
import socket

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.settimeout(1)

resultado = s.connect_ex(("10.0.0.1", 80))
s.close()

if resultado == 0:
    print("Puerto 80 — ABIERTO")
else:
    print("Puerto 80 — cerrado")
```

---

### 📌 Ejemplo 2 — Verificar varios puertos con una lista

```python
import socket

ip = "10.0.0.1"
puertos = [21, 22, 53, 80, 443]

for puerto in puertos:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)
    resultado = s.connect_ex((ip, puerto))
    s.close()

    estado = "ABIERTO" if resultado == 0 else "cerrado"
    print(f"Puerto {puerto:5} — {estado}")
```

---

### 📌 Ejemplo 3 — Identificar el servicio automáticamente

```python
import socket

def verificar_puerto(ip, puerto):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)
    resultado = s.connect_ex((ip, puerto))
    s.close()

    if resultado == 0:
        try:
            servicio = socket.getservbyport(puerto)
        except OSError:
            servicio = "desconocido"
        print(f"[+] Puerto {puerto:5} — ABIERTO  ({servicio})")
        return True
    return False

# Uso
verificar_puerto("10.0.0.1", 80)
verificar_puerto("10.0.0.1", 22)
```

---

### 📌 Ejemplo 4 — Banner Grabbing básico

```python
import socket

def obtener_banner(ip, puerto):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(2)
        s.connect((ip, puerto))

        # Enviamos un salto de línea para despertar el servicio
        s.send(b"\n")

        # Leemos la respuesta (el "banner")
        banner = s.recv(1024).decode("utf-8", errors="ignore").strip()
        s.close()
        return banner
    except:
        return "Sin banner"

# El puerto 22 (SSH) casi siempre tiene banner con la versión
banner = obtener_banner("10.0.0.1", 22)
print(f"Banner: {banner}")
# Ejemplo: "SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.6"
#           └────────────────────┘ ← versión exacta del servidor
```

> 💡 **¿Por qué importa el banner?**  
> Si el banner dice `OpenSSH_7.2`, puedes buscar en Google "OpenSSH 7.2 vulnerabilidades" y encontrar exploits conocidos. Eso es **enumeración**.

---

### 📌 Ejemplo 5 — Resolver un dominio a IP

```python
import socket

dominios = ["google.com", "github.com", "10.0.0.1"]

for dominio in dominios:
    try:
        ip = socket.gethostbyname(dominio)
        print(f"{dominio:20} → {ip}")
    except socket.gaierror:
        print(f"{dominio:20} → No se pudo resolver")
```

---

## 7. Escáner Completo con Banner Grabbing

```python
#!/usr/bin/env python3
"""
Escáner de Puertos con Banner Grabbing
Uso: python3 scanner.py
"""

import socket
import os

os.system("clear")


# ─── Configuración ────────────────────────────────────────────────────────────

IP_OBJETIVO  = "10.0.0.1"
RANGO_INICIO = 1
RANGO_FIN    = 500
TIMEOUT      = 0.5


# ─── Funciones ────────────────────────────────────────────────────────────────

def obtener_servicio(puerto: int) -> str:
    """Devuelve el nombre estándar del servicio en ese puerto."""
    try:
        return socket.getservbyport(puerto)
    except OSError:
        return "desconocido"


def obtener_banner(s: socket.socket) -> str:
    """
    Intenta leer el banner de bienvenida del servidor.
    Devuelve el texto o 'Sin banner' si no hay respuesta.
    """
    try:
        s.send(b"\n")
        raw = s.recv(1024)
        texto = raw.decode("utf-8", errors="ignore").strip()
        # Filtrar solo caracteres imprimibles
        return "".join(c for c in texto if c.isprintable() or c == " ")
    except Exception:
        return "Sin banner"


def escanear_puerto(ip: str, puerto: int) -> dict | None:
    """
    Escanea un puerto. Si está abierto devuelve un diccionario con la info.
    Si está cerrado devuelve None.
    """
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(TIMEOUT)
    resultado = s.connect_ex((ip, puerto))

    if resultado == 0:
        servicio = obtener_servicio(puerto)
        banner   = obtener_banner(s)
        s.close()
        return {
            "puerto"  : puerto,
            "servicio": servicio,
            "banner"  : banner
        }

    s.close()
    return None


def imprimir_encabezado(ip: str) -> None:
    print(f"\n{'═' * 70}")
    print(f"  🔍 Escáner de Puertos — Objetivo: {ip}")
    print(f"  Rango: {RANGO_INICIO}–{RANGO_FIN} | Timeout: {TIMEOUT}s")
    print(f"{'═' * 70}\n")
    print(f"  {'PUERTO':<8} {'SERVICIO':<15} {'BANNER'}")
    print(f"  {'─' * 60}")


def imprimir_resumen(abiertos: list) -> None:
    print(f"\n{'═' * 70}")
    print(f"  📊 RESUMEN — {len(abiertos)} puerto(s) abierto(s)")
    print(f"{'─' * 70}")

    if abiertos:
        for p in abiertos:
            banner_corto = p["banner"][:35] + "..." if len(p["banner"]) > 35 else p["banner"]
            print(f"  [+] {p['puerto']:<8} {p['servicio']:<15} {banner_corto}")
    else:
        print("  Sin puertos abiertos en el rango especificado.")

    print(f"{'═' * 70}\n")


# ─── Ejecución principal ──────────────────────────────────────────────────────

if __name__ == "__main__":

    imprimir_encabezado(IP_OBJETIVO)

    puertos_abiertos = []

    for puerto in range(RANGO_INICIO, RANGO_FIN + 1):
        info = escanear_puerto(IP_OBJETIVO, puerto)

        if info:
            banner_corto = info["banner"][:30] + "..." if len(info["banner"]) > 30 else info["banner"]
            print(f"  [+] {info['puerto']:<8} {info['servicio']:<15} {banner_corto}")
            puertos_abiertos.append(info)
        # Descomenta la siguiente línea para ver los cerrados también:
        # else:
        #     print(f"  [-] {puerto:<8} cerrado")

    imprimir_resumen(puertos_abiertos)
```

---

## 8. Errores Comunes

| Error | Causa | Solución |
|-------|-------|---------|
| `ConnectionRefusedError` | Puerto cerrado, el servidor rechazó | Usar `connect_ex()` en vez de `connect()` |
| `socket.timeout` | El puerto no respondió en el tiempo dado | Aumentar el timeout o manejar la excepción |
| `OSError: [Errno 111]` | Igual que `ConnectionRefusedError` | Mismo que arriba |
| `socket.gaierror` | No se pudo resolver el nombre de dominio | Verificar la IP/dominio y conexión a internet |
| `PermissionError` | Intentar usar `SOCK_RAW` sin ser root | Ejecutar con `sudo python3 script.py` |
| `UnicodeDecodeError` | El banner tiene bytes no-UTF8 | Usar `errors="ignore"` en `decode()` |

```python
# Manejo correcto de errores en un scanner
try:
    resultado = s.connect_ex((ip, puerto))
except socket.timeout:
    print(f"Puerto {puerto} — Timeout (probablemente filtrado)")
except OSError as e:
    print(f"Error en puerto {puerto}: {e}")
finally:
    s.close()  # Siempre se ejecuta, haya error o no
```

---

## 9. Buenas Prácticas

### 9.1 Scope — Variables locales vs globales

```python
# ❌ MAL — variable global dentro de función
ip = "10.0.0.1"

def escanear():
    print(ip)  # Funciona, pero es mala práctica

# ✅ BIEN — pasar como argumento
def escanear(ip: str, puerto: int):
    print(ip)  # ip es local a esta función

escanear("10.0.0.1", 80)
```

### 9.2 Usar `with` para cerrar automáticamente

```python
# ❌ MAL — puedes olvidar cerrar
s = socket.socket(...)
s.connect_ex(...)
# ... si hay un error aquí, s nunca se cierra

# ✅ BIEN — se cierra siempre, haya error o no
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.settimeout(1)
    s.connect_ex(("10.0.0.1", 80))
```

### 9.3 Type hints — código más legible

```python
# Sin type hints — ¿qué tipo es cada parámetro?
def escanear(ip, puerto):
    pass

# Con type hints — queda claro de un vistazo
def escanear(ip: str, puerto: int) -> dict | None:
    pass
```

---

## 10. Glosario

| Término | Definición |
|---------|-----------|
| **Socket** | Canal de comunicación entre dos máquinas |
| **Puerto** | Número (0-65535) que identifica un servicio en una máquina |
| **TCP** | Protocolo confiable — verifica que los datos lleguen |
| **UDP** | Protocolo rápido — no verifica entrega |
| **Banner** | Mensaje de bienvenida que envía un servidor al conectarse |
| **Banner Grabbing** | Técnica para obtener ese banner e identificar la versión del software |
| **Timeout** | Tiempo máximo de espera antes de asumir que no hay respuesta |
| **`connect_ex()`** | Versión de `connect()` que devuelve un código en vez de lanzar excepción |
| **Enumeración** | Proceso de recopilar información sobre un objetivo (versiones, servicios, usuarios) |
| **Port Scanner** | Herramienta que verifica qué puertos están abiertos en una IP |

---

> ⚠️ **Aviso legal:** Usa estos scripts únicamente en tu propia red o en entornos de práctica autorizados (TryHackMe, HackTheBox, tu propio lab). Escanear redes ajenas sin permiso es ilegal.

---

*Documentación generada para el roadmap de ciberseguridad · Fase 1 → Python para redes*
