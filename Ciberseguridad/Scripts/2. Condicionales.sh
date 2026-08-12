#!/bin/bash
clear
conectados=$(netstat -ano | grep "CONNECTED" | wc -l)
STREAM=$(netstat -ano | grep "STREAM" | wc -l)
ESTABLISHED=$(netstat -ano | grep "ESTABLISHED" | wc -l)
CLOSE_WAIT=$(netstat -ano | grep "CLOSE_WAIT" | wc -l)

echo "=============== Analisis de Sockets Unix [ Detalles ] ===================="
echo ""
netstat -ano | grep "unix" | awk '{print$6}' | sort | uniq -c | sort -rn
echo ""
echo "=============== Analisis de Sockets Unix [ Resumen ] ===================="
echo "sockets unix tipo CONNECTED    $conectados"
echo "sockets unix tipo STREAM       $STREAM"
echo "sockets unix tipo ESTABLISHED  $ESTABLISHED"
echo "sockets unix tipo CLOSE_WAIT   $CLOSE_WAIT"

if [ $ESTABLISHED -gt 10 ]; then     
echo ""
echo "hay $ESTABLISHED conexiones activas de ESTABLISHED - revisar"
else
echo ""
echo "hay $ESTABLISHED conexiones activas de ESTABLISHED - cantidad normal (Min 10)"
fi
echo ""
if [ $conectados -gt 800 ]; then
echo "hay $conectados conexiones activas de CONNECTED - revisar"
else
echo "hay $conectados conexiones activas de CONNECTED - cantidad normal (Min 800)"
fi
echo ""

#igual que "-eq" , diferente de "-ne" , mayor que "-gt" , menor que "-lt" , mayor o igual que "-ge" , menor o igual que "-le"
