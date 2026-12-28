# CV web · Acceso mediante enlace

CV de Xabi Lastra Vázquez. La página mantiene su diseño turquesa y crema y muestra dos descargas PDF nativas en la cabecera, junto con los iconos de correo y LinkedIn. En contacto solo aparecen los dos iconos. Ambos PDF conservan los colores turquesa y blanco. El número profesional aparece únicamente en el CV descargable; no se muestra en el HTML ni en la carta. Quienes descarguen el CV podrán verlo y compartir el archivo.

## Importante: privacidad y despliegue

1. Cambia la visibilidad del repositorio GitHub a **Private**, antes de subir esta revisión. La aplicación pública de Streamlit puede conectarse a un repositorio privado; si es necesario, autoriza ese acceso en Streamlit.
2. En Streamlit, abre la aplicación > Settings > Sharing y deja la aplicación pública. Su página sin el enlace completo será genérica, sin el contenido personal.
3. En Settings > Secrets, crea la variable `ACCESS_TOKEN` con una clave aleatoria de al menos 32 caracteres; **no la guardes en el repositorio**.
   Ejemplo de formato, NO uses esta clave de ejemplo:
   ```toml
   ACCESS_TOKEN = "TU_CLAVE_ALEATORIA_PRIVADA_DE_AL_MENOS_32_CARACTERES"
   ```
4. Actualiza el código del repositorio en la carpeta que ya usa Streamlit, manteniendo el nombre `CV_Xabi_Lastra_Streamlit_new`.
5. **Elimina la antigua carpeta `CV_Xabi_Lastra_Streamlit_new/static` del repositorio.** Los PDF de la revisión actual están en `documents/` y la app solo los registra como descargas tras validar la clave.
6. La configuración raíz `.streamlit/config.toml` debe incluir `[server]` con `enableStaticServing = false`. Si no existe esa configuración, Streamlit desactiva los archivos estáticos por defecto. La aplicación deniega el acceso si la configuración estática sigue activa.
7. Reinicia la aplicación si Streamlit lo requiere. Comprueba en una ventana de incógnito que la URL base no revela información, y que el enlace con clave sí abre el CV y permite descargar los dos PDF.

El enlace de acceso tiene el formato:
`https://cv-xabi-lastra.streamlit.app/?acceso=TU_CLAVE_ALEATORIA`

Solo comparte el enlace completo con quienes quieras que lo vean. Es un acceso por clave compartida, no identificación individual. El enlace se puede reenviar, y cambiar la clave no elimina copias o documentos ya descargados. La página pública sin clave puede indexarse; no se renderizan datos personales en la página de acceso.

## Ejecutar localmente

En la carpeta de la aplicación:
```bash
pip install -r requirements.txt
streamlit run app.py
```

Para probar localmente, crea `.streamlit/secrets.toml` (gitignored) con el token elegido y accede a `http://localhost:8501/?acceso=TU_CLAVE`. La vista protegida de Streamlit es la única que se debe publicar. El archivo `index.html` es la plantilla y permite previsualizar localmente el diseño con los PDF de la carpeta `documents`. No lo publiques independientemente.

Montserrat está incrustada con licencia OFL; consulta FONT_LICENSE.txt.
