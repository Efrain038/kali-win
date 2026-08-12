#!/bin/bash
clear

# Fecha y hora del análisis
echo "Análisis: $(date)"
echo ""

# IPs
ip_publica=$(curl -s ipinfo.io/ip)
ip_privada=$(hostname -I | awk '{print $1}')
ip_loopback=$(ip addr show lo | grep "inet" | awk '{print $2}' | cut -d/ -f1)

echo "=============== IPs ===================="
echo "IP Pública:  $ip_publica"
echo "IP Privada:  $ip_privada"
echo "IP Loopback: $ip_loopback"
echo "========================================"

# Conexiones activas
echo ""
echo "========= Análisis de Puertos =========="
netstat -ano | awk '{print $6}' | sort | uniq -c | sort -rn
echo "========================================"

# Dispositivos en la red
echo ""
echo "========= Dispositivos en la red ======="
nmap -sn $(hostname -I | awk '{print $1}')/24 | grep "report for"
echo "========================================"