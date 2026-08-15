# Documentación: Escáner de Puertos y Banner Grabbing en Python

## 1. Conceptos Clave Utilizados

### Formateo de Salida (`f-strings`)
Para alinear la salida en la consola y hacerla legible, se utiliza el especificador de ancho `:5`.
- **Sintaxis:** `{variable:5}`
- **Función:** Reserva 5 espacios de texto. Si el número es corto (ej. `22`), rellena con espacios a la izquierda. Si es largo, se expande.
- **Ejemplo:** `Puerto {22:5}` → `"Puerto    22"`

### Ámbito de Variables (Scope)
- **Variables Locales:** Definidas dentro de la función. Tienen prioridad y no afectan al resto del programa. Es la forma más segura de trabajar.
- **Variables Globales:** Definidas fuera. Usarlas dentro de una función es posible, pero riesgoso si se intenta modificar su valor.
- **Recomendación:** Definir `ip` y `rango` dentro de la función o pasarlos como argumentos para mantener el código aislado y reutilizable.

### Banner Grabbing
Técnica para obtener información detallada del servicio que corre en un puerto abierto.
- **Qué es:** Leer el mensaje de bienvenida que el servidor envía automáticamente tras establecer la conexión.
- **Utilidad:** Revela la versión exacta del software (ej. `OpenSSH 7.9`), permitiendo identificar vulnerabilidades específicas.
- **Nota:** El mensaje "Protocol mismatch" que a veces aparece es una respuesta normal del servidor ante una conexión de prueba; no es un error del script.

---

## 2. Código Final del Escáner

Este script incluye:
- Escaneo de un rango de puertos.
- Detección de nombre de servicio (`getservbyport`).
- **Banner Grabbing** (lectura de versión).
- Manejo de tiempos de espera (`timeout`).
- Salida formateada y alineada.

```python
import socket

def escanear_puertos(ip_objetivo, rango_puertos):
    """
    Escanea un rango de puertos en una IP dada, identifica servicios
    y intenta obtener el banner de bienvenida.
    """
    print(f"--- Iniciando escaneo en {ip_objetivo} ---")
    print(f"{'PUERTO':<10} {'ESTADO':<10} {'SERVICIO':<15} {'BANNER'}")
    print("-" * 60)

    # Iterar sobre cada puerto en el rango
    for puerto in rango_puertos:
        try:
            # 1. Crear socket
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.5) # Tiempo de espera corto para ser rápidos
            
            # 2. Intentar conectar
            resultado = s.connect_ex((ip_objetivo, puerto))
            
            if resultado == 0:
                # Puerto ABIERTO
                estado = "ABIERTO"
                
                # A. Identificar servicio estándar
                try:
                    servicio = socket.getservbyport(puerto)
                except OSError:
                    servicio = "desconocido"
                
                # B. Banner Grabbing (Intentar leer la bienvenida)
                banner = ""
                try:
                    # Enviamos un salto de línea para "despertar" al servicio si es necesario
                    s.send(b"\n") 
                    # Leemos hasta 1024 bytes
                    banner_raw = s.recv(1024)
                    banner = banner_raw.decode('utf-8', errors='ignore').strip()
                    # Limpiamos caracteres de control extraños
                    banner = "".join(filter(lambda x: x.isprintable() or x == ' ', banner))
                except Exception:
                    banner = "Sin banner / Timeout"
                
                # Imprimir resultado formateado
                # :5 alinea el número de puerto en 5 espacios
                print(f"{puerto:<10} {estado:<10} {servicio:<15} {banner}")
                
            else:
                # Puerto CERRADO (Opcional: comentar esta línea para no ver los cerrados)
                # estado = "cerrado"
                # print(f"{puerto:<10} {estado:<10} {'-':<15} -")
                pass

            # 3. Cerrar conexión
            s.close()
            
        except Exception as e:
            print(f"Error en puerto {puerto}: {e}")

# ==========================================
# CONFIGURACIÓN DE EJECUCIÓN
# ==========================================

if __name__ == "__main__":
    # Definición LOCAL de variables (no afectan al resto del script)
    ip = "10.0.0.1"           # Cambia esto por tu IP objetivo
    rango = range(1, 101)     # Escanea del puerto 1 al 100
    
    # Ejecutar el escáner
    escanear_puertos(ip, rango)   


3. Cómo Usar Este Script
Guardar: Copia el código anterior y guárdalo en un archivo llamado escaner.py.
Requisitos: Necesitas tener Python instalado. No requiere librerías externas (usa socket que viene por defecto).
Ejecutar: Abre tu terminal o consola, navega a la carpeta del archivo y escribe:
python escaner.py

Modificar Objetivo: Edita las líneas al final del script donde dice:
ip = "10.0.0.1"       # Pon la IP que quieras
rango = range(1, 101) # Pon el rango deseado (ej. range(1, 1000) para 1000 puertos)

4. Notas Legales y Éticas
Advertencia: El escaneo de puertos y la obtención de banners en redes que no te pertenecen o sin autorización explícita del propietario pueden ser ilegales y violar leyes de ciberseguridad. Utiliza este script únicamente en:

Tu propia red local.
Equipos de los que eres administrador.
Entornos de práctica autorizados (como HackTheBox, TryHackMe o laboratorios propios).

### Instrucciones para guardar:
1.  Selecciona todo el texto dentro del bloque de código de arriba.
2.  Copia (`Ctrl+C` o `Cmd+C`).
3.  Abre un editor de texto (Bloc de notas, VS Code, etc.).
4.  Pega el contenido.
5.  Guarda el archivo como `documentacion_escaner.md`.
   