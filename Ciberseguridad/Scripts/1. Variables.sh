#!/bin/bash
clear
# Ip publica (la ip que ve el mundo exterior, la que te da tu proveedor de internet)
ip_publica=$(curl -s ipinfo.io/ip) 
# ip privada (la ip dentro de tu casa o empresa, la que te da tu router)
ip_privada=$(hostname -I | awk '{print $1}')
# ip loopback (ip que usa la pc para hablar consigo misma)
ip_loopback=$(ip addr show lo | grep "inet" | awk '{print $2}' | cut -d/ -f1)

# Analisis de IPs con netstat (escaneo de puertos y servicios)
analisis_puertos=$(netstat -ano | awk '{print $6}' | sort | uniq -c | sort -rn)
echo "=============== IPs ===================="
echo "Ip públicas: $ip_publica"
echo "Ip privadas: $ip_privada"
echo "Ip loopback: $ip_loopback"
echo "================================"
echo "=============== Analisis de Puertos ===================="
echo "$analisis_puertos"
echo "================================"