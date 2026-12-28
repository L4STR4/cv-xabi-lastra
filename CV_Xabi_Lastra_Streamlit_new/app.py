"""CV web de Xabi Lastra Vázquez. Ejecutar con streamlit run app.py."""
from pathlib import Path
import re
import streamlit as st

st.set_page_config(
    page_title="Xabi Lastra Vázquez | CV profesional",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="collapsed",
)

html = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
page_css = re.search(r"<style>(.*?)</style>", html, flags=re.DOTALL).group(1)
body = re.search(r"<body>(.*?)</body>", html, flags=re.DOTALL).group(1)
# Streamlit serves the public PDF from the app/static route. The HTML uses a
# local relative path when opened independently from the project folder.
static_dir = Path(__file__).with_name("static")
downloads = [
    ("CV_Xabi_Lastra_Publico.pdf", "CV_Xabi_Lastra.pdf", "Descargar CV en PDF", "descargar-cv"),
    ("Carta_de_Presentacion_Xabi_Lastra.pdf", "Carta_de_Presentacion_Xabi_Lastra.pdf", "Descargar carta de presentación en PDF", "descargar-carta"),
]
static_enabled = st.get_option("server.enableStaticServing")
for source, filename, label, anchor in downloads:
    if static_enabled:
        body = body.replace(f'href="static/{source}"', f'href="app/static/{source}"')
    else:
        body = body.replace(
            f'href="static/{source}" download="{filename}"',
            f'href="#{anchor}"'
        )
# The CV is static, local, and contains no untrusted or dynamic HTML.
host_css = """
[data-testid="stAppViewContainer"] {background: #fff8ec;}
[data-testid="stMainBlockContainer"] {max-width:none;padding:0!important;}
[data-testid="stVerticalBlock"] {gap:0;}
[data-testid="stHeader"] {background:transparent;pointer-events:none;height:0;}
[data-testid="stToolbar"] {display:none;}
[data-testid="stMain"] {padding-top:0!important;}
"""
st.html(f"<style>{page_css}{host_css}</style>{body}")

if not static_enabled:
    # Native Streamlit downloads also work without the optional root config.
    st.html("<style>[data-testid='stDownloadButton']{max-width:1064px;margin:0 auto 20px;padding:0 20px;}[data-testid='stDownloadButton'] button{background:#075c5d;color:white;border:1px solid #075c5d;font-family:Montserrat,sans-serif;}</style>")
    for source, filename, label, anchor in downloads:
        st.html(f'<div id="{anchor}" style="scroll-margin-top:24px"></div>')
        st.download_button(label, data=(static_dir / source).read_bytes(),
                           file_name=filename, mime="application/pdf",
                           key=anchor, on_click="ignore")
