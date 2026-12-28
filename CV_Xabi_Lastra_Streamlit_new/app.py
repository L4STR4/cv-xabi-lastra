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
public_pdf = Path(__file__).with_name("static") / "CV_Xabi_Lastra_Publico.pdf"
static_enabled = st.get_option("server.enableStaticServing")
if static_enabled:
    body = body.replace('href="static/CV_Xabi_Lastra_Publico.pdf"', 'href="app/static/CV_Xabi_Lastra_Publico.pdf"')
else:
    # Preserve a working download if the hidden root config was not uploaded.
    body = body.replace(
        'href="static/CV_Xabi_Lastra_Publico.pdf" download="CV_Xabi_Lastra.pdf"',
        'href="#descargar-cv"'
    ).replace('<footer>Xabi Lastra Vázquez</footer>',
              '<footer id="descargar-cv">Xabi Lastra Vázquez</footer>')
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
    st.html("<style>[data-testid='stDownloadButton']{max-width:1064px;margin:0 auto 32px;padding:0 20px;}[data-testid='stDownloadButton'] button{background:#075c5d;color:white;border:1px solid #075c5d;font-family:Montserrat,sans-serif;}</style>")
    st.download_button("Descargar CV en PDF", data=public_pdf.read_bytes(),
                       file_name="CV_Xabi_Lastra.pdf", mime="application/pdf",
                       on_click="ignore")
