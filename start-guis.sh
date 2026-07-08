#!/bin/bash

# Colores para mejor legibilidad
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}  ENTORNO GUI EN CODESPACES${NC}"
echo -e "${BLUE}========================================${NC}"

# Instalar dependencias
echo -e "${YELLOW}📦 Instalando paquetes...${NC}"
sudo apt-get update -qq
sudo apt-get install -y -qq python3-tk xvfb x11vnc novnc websockify x11-xserver-utils xfonts-base

# Configurar variables
export DISPLAY=:99
XVFB_SCREEN=99
VNC_PORT=5900
WEB_PORT=6080

# Iniciar servicios
echo -e "${YELLOW}🖥️  Iniciando Xvfb...${NC}"
Xvfb :$XVFB_SCREEN -screen 0 1024x768x24 &
sleep 2

echo -e "${YELLOW}🔌 Iniciando x11vnc...${NC}"
x11vnc -display :$XVFB_SCREEN -forever -nopw -shared -listen localhost -rfbport $VNC_PORT &
sleep 2

echo -e "${YELLOW}🌐 Iniciando noVNC...${NC}"
websockify --web /usr/share/novnc $WEB_PORT localhost:$VNC_PORT &
sleep 2

echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}✅ ENTORNO GUI LISTO${NC}"
echo -e "${GREEN}========================================${NC}"
echo -e "\n${BLUE}📌 SIGUIENTES PASOS:${NC}"
echo "  1. Ve a la pestaña 'Ports' en Codespaces."
echo "  2. Busca el puerto 6080 y hazlo 'Public'."
echo "  3. Abre: https://[tu-codespace]-6080.preview.app.github.dev/vnc.html"
echo "  4. En otra terminal, ejecuta: python3 contador.py"
echo -e "\n${YELLOW}🔄 Presiona Ctrl+C para detener los servicios.${NC}"

# Mantener el script activo
wait