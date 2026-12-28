# CV web · Acceso público

CV profesional de Xabi Lastra Vázquez. Diseño en turquesa y crema, fuente Montserrat y retrato actualizado. Los dos PDF se descargan directamente desde la cabecera; los iconos de LinkedIn y correo aparecen arriba y en Contacto profesional.

## Despliegue

- Repositorio GitHub privado, con acceso autorizado a Streamlit Community Cloud.
- Aplicación Streamlit pública: https://cv-xabi-lastra.streamlit.app/
- Archivo principal: `CV_Xabi_Lastra_Streamlit_new/app.py`.
- No requiere contraseña, token, ni configurar Secrets.
- Los PDF actualizados están en `documents/`. La carpeta estática anterior se ha retirado y la publicación estática está desactivada.

El número de teléfono profesional está en el CV PDF, no en la web ni en la carta. Cualquier visitante de esta aplicación pública puede descargar el CV y consultar ese número.

## Ejecutar localmente

En la carpeta de la aplicación:

```bash
pip install -r requirements.txt
streamlit run app.py
```

El HTML de esta carpeta es también una vista previa local con enlaces relativos a los PDF de `documents/`. Montserrat está incrustada con licencia OFL; consulta FONT_LICENSE.txt.
