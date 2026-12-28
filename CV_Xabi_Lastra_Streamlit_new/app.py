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
