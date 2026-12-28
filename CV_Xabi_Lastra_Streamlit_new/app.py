"""CV web con acceso por enlace y descargas nativas. streamlit run app.py."""
from pathlib import Path
import hmac
import re
import streamlit as st

# Generic metadata so the unauthenticated page doesn't advertise personal info.
st.set_page_config(
    page_title="Perfil profesional | Acceso por enlace",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Fail closed: never render personal data or register download widgets without
# a valid bearer token from Streamlit Secrets. The key is NOT stored in GitHub.
try:
    expected = st.secrets.get("ACCESS_TOKEN", "")
except Exception:
    expected = ""
provided = st.query_params.get("acceso", "")
valid = (
    isinstance(expected, str)
    and isinstance(provided, str)
    and 32 <= len(expected) <= 256
    and len(provided) == len(expected)
    and hmac.compare_digest(expected.encode("utf-8"), provided.encode("utf-8"))
)
if not valid or st.get_option("server.enableStaticServing"):
    st.html("""
    <style>
    [data-testid="stAppViewContainer"]{background:#fff8ec;color:#173b39}
    [data-testid="stMainBlockContainer"]{max-width:760px;padding-top:12vh}
    [data-testid="stToolbar"]{display:none}
    .access-card{background:white;border:1px solid #c7ddd4;border-radius:18px;padding:36px 30px}
    .access-card h1{color:#075c5d;font-size:clamp(25px,4vw,34px);line-height:1.15;margin:0 0 16px}
    .access-card p{color:#466260;font-size:16px;line-height:1.6;margin:0}
    </style>
    <div class="access-card">
      <h1>Perfil profesional</h1>
      <p>Esta página requiere el enlace completo de acceso. Utiliza el enlace que has recibido.</p>
    </div>
    """)
    st.stop()

# Personal data only loaded after access verification.
root = Path(__file__).parent
html = (root / "index.html").read_text(encoding="utf-8")
page_css = re.search(r"<style>(.*?)</style>", html, flags=re.DOTALL).group(1)

def part(name):
    match = re.search(rf"<!-- {name} START -->(.*?)<!-- {name} END -->", html, flags=re.DOTALL)
    if not match:
        raise ValueError(f"Missing template part: {name}")
    return match.group(1)

def wrap(markup, classes=""):
    return f'<div class="cv {classes}">{markup}</div>'

# Native download buttons are actual Streamlit widgets, placed directly in the
# left portion of the header. No hash links, static routes or fallback buttons.
host_css = """
[data-testid="stAppViewContainer"]{background:#fff8ec;}
[data-testid="stMainBlockContainer"]{max-width:none;padding:0!important;}
[data-testid="stMainBlockContainer"]>[data-testid="stVerticalBlock"]{gap:0;}
[data-testid="stHeader"]{background:transparent;pointer-events:none;height:0;}
[data-testid="stToolbar"]{display:none;}
[data-testid="stMain"]{padding-top:0!important;}
.st-key-cv_banner{background:#075c5d;color:white;width:100%;margin:0!important;padding:0;box-sizing:border-box;}
.st-key-cv_banner .cv{background:transparent;color:white;padding:0;overflow:visible}
.st-key-cv_hero{width:100%;max-width:1120px;margin:0 auto;padding:44px 28px 48px;box-sizing:border-box}
.st-key-cv_hero [data-testid="stHorizontalBlock"]{align-items:center;}
.st-key-cv_hero [data-testid="stColumn"]{min-width:0;}
.st-key-cv_hero .cv h1{margin-top:19px}
.st-key-cv_downloads{margin-top:8px;gap:12px;flex-wrap:wrap}
.st-key-cv_downloads [data-testid="stDownloadButton"]{width:auto;max-width:100%}
.st-key-cv_downloads [data-testid="stDownloadButton"] button{min-height:44px;border-radius:7px;padding:10px 18px;font:700 14px/1.35 Montserrat,system-ui,sans-serif;letter-spacing:0;border:1px solid #a7eee0;box-shadow:none;background:#a7eee0;color:#075c5d}
.st-key-cv_downloads [data-testid="stDownloadButton"] button p{margin:0;color:inherit;font:inherit;}
.st-key-cv_downloads [data-testid="stDownloadButton"] button:hover{background:#c5f8ee;border-color:#c5f8ee;color:#075c5d;}
.st-key-cv_downloads [data-testid="stBaseButton-secondary"]{background:transparent;border-color:#83b9aa;color:white;}
.st-key-cv_downloads [data-testid="stBaseButton-secondary"]:hover{background:rgba(255,255,255,.07);border-color:white;color:white;}
.st-key-cv_downloads [data-testid="stDownloadButton"] button:focus-visible{outline:2px solid #a7eee0;outline-offset:3px;}
.st-key-cv_hero .cv .actions{margin-top:0}
@media(max-width:850px){.st-key-cv_hero{padding:36px 28px 44px} .st-key-cv_downloads [data-testid="stDownloadButton"] button{padding:10px 12px}}
@media(max-width:620px){.st-key-cv_hero{padding:35px 17px}.st-key-cv_hero [data-testid="stHorizontalBlock"]{flex-direction:column;gap:24px}.st-key-cv_hero [data-testid="stColumn"]{width:100%!important;flex:1 1 100%!important;}.st-key-cv_downloads{gap:10px}}
@media print{.st-key-cv_downloads{display:none}.st-key-cv_banner{background:white;color:#173b39}.st-key-cv_banner .cv{color:#173b39}.st-key-cv_banner .hero-panel{display:none}}
"""
st.html(f"<style>{page_css}{host_css}</style>")

with st.container(key="cv_banner", gap="small"):
    st.html(wrap(part("TOPBAR")))
    with st.container(key="cv_hero", gap="small"):
        copy, panel = st.columns([1.4, .82], gap="large", vertical_alignment="center")
        with copy:
            st.html(wrap('<div class="hero-copy" id="inicio">' + part("INTRO") + '</div>'))
            with st.container(key="cv_downloads", horizontal=True, gap="small"):
                st.download_button(
                    "Currículum PDF",
                    data=(root / "documents" / "CV_Xabi_Lastra_Publico.pdf").read_bytes(),
                    file_name="CV_Xabi_Lastra.pdf",
                    mime="application/pdf",
                    key="cv_file",
                    type="primary",
                    on_click="ignore",
                    icon=":material/download:",
                )
                st.download_button(
                    "Carta presentación PDF",
                    data=(root / "documents" / "Carta_de_Presentacion_Xabi_Lastra.pdf").read_bytes(),
                    file_name="Carta_de_Presentacion_Xabi_Lastra.pdf",
                    mime="application/pdf",
                    key="letter_file",
                    on_click="ignore",
                    icon=":material/download:",
                )
            # Reuse the two icon links from the authorized contact panel.
            # The HTML preview has its own relative download buttons, which are
            # intentionally excluded from the Streamlit render.
            main = part("MAIN")
            contact = re.search(r'<section id="contacto".*?</section>', main, flags=re.DOTALL).group(0)
            icon_links = "".join(re.findall(r'<a class="button secondary icon-button".*?</a>', contact, flags=re.DOTALL))
            st.html(wrap('<div class="actions">' + icon_links + '<a class="button secondary" href="#experiencia">Ver trayectoria</a></div>'))
        with panel:
            st.html(wrap(part("PANEL")))
st.html(wrap(part("MAIN")))
