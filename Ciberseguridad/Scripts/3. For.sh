#!/bin/bash
clear
# For
hosts=$(nmap -sn $(hostname -I | awk '{print $1}')/24 | grep "report for" | awk '{print $5}')

echo $hosts
echo "Escaneando hosts en la red..."
for host in $hosts; do #le cambiamos el nombre de la variable a "host" para que sea más descriptivo
    echo "Escaneando $host..."
    ping -c 1 $host > /dev/null 2>&1 # mandamos un ping a cada host y filtramos lo importante para que no se vea en pantalla, solo nos interesa el resultado del ping
resultado=$? 
num=$((num+1))
echo "==================================================================="
echo $num"."
echo ""

    if [ $resultado -eq 0 ]; then # creamos la condicon, si el resultado es correcto ($? -eq 0) entonces...
        echo "$host - esta vivo"
    else
        echo "$host - no esta vivo - revisar"
    fi
done