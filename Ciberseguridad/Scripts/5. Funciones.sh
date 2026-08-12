#!/bin/bash
clear

echo "Escaneando hosts en la red..."
ips=$(nmap -sn $(hostname -I | awk '{print $1}')/24 | grep "report for" | awk '{print $5}')
echo "----------------------------------------------------------------"
echo ""
echo $ips
echo ""
echo "----------------------------------------------------------------"
# funcion
escanear_host() {
    local host=$1
    echo "--- Escaneando $host ---"
    nmap -sV --open "$host"
}

read -p "Ingresa la IP que quieres escanear: " ip_usuario

if [ -z "$ip_usuario" ]; then
    echo "❌ No ingresaste ninguna IP."
    exit 1
fi

escanear_host "$ip_usuario"



