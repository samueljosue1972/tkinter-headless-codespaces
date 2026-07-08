import subprocess
import time
import os
import sys

def setup_gui():
    print("=" * 60)
    print("🔧 CONFIGURANDO ENTORNO GUI EN CODESPACES")
    print("=" * 60)
    
    # 1. Instalar dependencias
    print("\n📦 Instalando paquetes necesarios...")
    paquetes = [
        "python3-tk", 
        "xvfb", 
        "x11vnc", 
        "novnc", 
        "websockify", 
        "x11-xserver-utils", 
        "xfonts-base"
    ]
    
    try:
        subprocess.run("sudo apt-get update -qq", shell=True, check=True)
        subprocess.run(f"sudo apt-get install -y -qq {' '.join(paquetes)}", shell=True, check=True)
        print("✅ Paquetes instalados correctamente.")
    except subprocess.CalledProcessError:
        print("❌ Error al instalar paquetes. Revisa tu conexión.")
        return
    
    # 2. Iniciar Xvfb
    print("\n🖥️  Iniciando Xvfb (pantalla virtual)...")
    subprocess.Popen(["Xvfb", ":99", "-screen", "0", "1024x768x24"])
    time.sleep(2)
    
    # 3. Iniciar x11vnc
    print("🔌 Iniciando x11vnc (servidor VNC)...")
    subprocess.Popen([
        "x11vnc", 
        "-display", ":99", 
        "-forever", 
        "-nopw", 
        "-shared", 
        "-listen", "localhost", 
        "-rfbport", "5900"
    ])
    time.sleep(2)
    
    # 4. Iniciar noVNC
    print("🌐 Iniciando noVNC (servidor web)...")
    subprocess.Popen([
        "websockify", 
        "--web", "/usr/share/novnc", 
        "6080", 
        "localhost:5900"
    ])
    time.sleep(2)
    
    # 5. Instrucciones finales
    print("\n" + "=" * 60)
    print("✅ ENTORNO GUI LISTO")
    print("=" * 60)
    print("\n📌 SIGUIENTES PASOS EN CODESPACES:")
    print("  1. Ve a la pestaña 'Ports'.")
    print("  2. Busca el puerto 6080 y cámbialo de 'Private' a 'Public'.")
    print("  3. Copia la URL que aparece (ej. https://...-6080.preview.app.github.dev).")
    print("  4. Abre esa URL en tu navegador y añade '/vnc.html' al final.")
    print("  5. En otra terminal, ejecuta: python3 contador.py")
    print("  6. ¡Verás tu GUI en el navegador!")
    print("\n🔄 Los servicios están activos. Presiona Ctrl+C para detenerlos.")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n👋 Deteniendo servicios...")
        os.system("pkill Xvfb; pkill x11vnc; pkill websockify")
        print("✅ Servicios detenidos.")

if __name__ == "__main__":
    setup_gui()