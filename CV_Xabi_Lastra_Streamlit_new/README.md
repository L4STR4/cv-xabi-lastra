# CV web · Xabi Lastra Vázquez

Versión web adaptable a móviles y ordenadores, lista para Streamlit Community Cloud. Incluye la fotografía facilitada por Xabi, el correo y la localidad. No contiene el número de teléfono. La fuente Montserrat está incrustada para que la web funcione sin depender de un servicio de tipografías externo.

## Ejecutar en local

1. Abre esta carpeta con VS Code.
2. En la terminal:
   ```bash
   python -m venv .venv
   # Windows (PowerShell)
   .venv\Scripts\Activate.ps1
   # Linux/macOS (en lugar del comando de Windows)
   source .venv/bin/activate
   pip install -r requirements.txt
   streamlit run app.py
   ```
3. Abre la dirección local indicada en la terminal.

## Publicar en Streamlit Community Cloud

1. Crea un repositorio nuevo en GitHub. Por ejemplo, con nombre `cv-xabi-lastra`.
2. Sube **el contenido de esta carpeta** al repositorio, incluyendo `app.py`, `index.html`, `requirements.txt` y la carpeta `.streamlit`. No subas el ZIP sin extraer.
3. Entra en [Streamlit Community Cloud](https://share.streamlit.io/) e inicia sesión.
4. Selecciona **Create app**, indica que ya tienes una app, elige el repositorio, la rama (normalmente `main`) y como archivo principal `app.py`.
5. Si está disponible, elige un subdominio como `cv-xabi-lastra` y despliega. Streamlit mostrará la URL real asignada.

Documentación: https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy

## Editar el CV web

Cambia el contenido de `index.html` y sube los cambios a GitHub. Streamlit detectará la actualización. El HTML también funciona abriéndolo directamente en un navegador: no requiere JavaScript, servidores ni dependencias externas.

Antes de publicar, revisa el contenido y la configuración de acceso. Una aplicación pública permite que cualquier persona con el enlace vea los datos publicados.

## LinkedIn y descarga en PDF

El enlace de LinkedIn apunta al perfil de Xabi. Para actualizarlo, reemplaza su URL en `index.html`. La descarga pública está en `static/CV_Xabi_Lastra_Publico.pdf` y no incluye teléfono. Para sustituirla, guarda el PDF público nuevo con el mismo nombre. Mantén activado `enableStaticServing=true` en la configuración de Streamlit. En Streamlit Cloud, la configuración se coloca en `.streamlit/config.toml` en la raíz del repositorio.

## Carta de presentación

La web conserva el fondo crema. Junto al CV, la carta de presentación está disponible en PDF con dos accesos: en la cabecera y en contacto. Los archivos públicos están en `static/`. Los dos botones nativos también funcionan si no se ha subido la configuración de archivos estáticos.
