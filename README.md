# tkinter-headless-codespaces

Guía didáctica para ejecutar aplicaciones Tkinter en GitHub Codespaces usando Xvfb, x11vnc y noVNC.

## ¿Qué aprenderás?
- Por qué Tkinter no funciona directamente en entornos headless (sin pantalla).
- Cómo usar **Xvfb** para crear una pantalla virtual en memoria.
- Cómo transmitir esa pantalla a tu navegador con **x11vnc** y **noVNC**.
- Cómo automatizar todo el proceso con scripts.

## Requisitos
- Una cuenta de GitHub con acceso a Codespaces.
- Navegador web moderno.

## Pasos Rápidos

1.  **Abre este repositorio en Codespaces.**
2.  **Ejecuta el script de configuración:**
    ```bash
    python3 setup-gui.py