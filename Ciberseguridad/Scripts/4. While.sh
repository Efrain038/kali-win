#!/bin/bash

while true; do
    clear

    echo "======== Monitor de red $(date) ========"
    echo "____________________________________________________________"
    echo ""

    X=$(netstat -ano |awk '{print $6}' |sort | uniq -c | sort -rn )
    echo "$X"
    echo "____________________________________________________________"
    Y=$(netstat -ano | grep -c "CONNECTED")
    echo "Cantidad de conexiones unix tipo CONNECTED: $Y"

    if [ $Y -ge 800 ]; then
        echo "Se supero la cantidad de conexiones unix tipo CONNECTED - revisar (Min 800) ($Y)"
        break
    else
        echo "Cantidad de conexiones unix tipo CONNECTED: ($Y)"
    fi
    sleep 0.2
done
