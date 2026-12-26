from pathlib import Path

import streamlit as st

from .config import Settings

DESIGN = Path(__file__).resolve().parents[2] / "design"


def render(document: str) -> None:
    """Embed only repository-owned markup. Keep settings out of the HTML."""
    st.set_page_config(page_title="Market Lens", layout="wide")
    st.html("""
        <style>
        [data-testid="stHeader"] {display:none}
        [data-testid="stMainBlockContainer"] {padding:0; max-width:none}
        [data-testid="stAppViewContainer"], [data-testid="stMain"] {position:static; overflow:visible}
        [data-testid="stApp"] {position:relative; overflow:visible}
        iframe[title="Market Lens"] {display:block; min-height:100dvh}
        </style>
    """)
    st.iframe(document, alt="Market Lens")


def start_page(settings: Settings) -> str:
    prices = ("Klucz dostawcy jest ustawiony." if settings.price_api_key else
              "Do pobierania cen ustaw PRICE_API_KEY. Import CSV nie wymaga klucza.")
    reports = ("Identyfikacja SEC jest ustawiona." if settings.edgar_identity else
               "Do pobierania raportów ustaw EDGAR_IDENTITY w pliku .env.")
    assistant = ("Model jest wybrany." if settings.ollama_model else
                 "Aby wybrać lokalny model, ustaw OLLAMA_MODEL w pliku .env.")
    css = (DESIGN / "style.css").read_text(encoding="utf-8")
    return f"""<!doctype html><html lang="pl"><meta charset="utf-8">
    <style>{css}
    section p, article p {{color:var(--muted); margin-top:8px; overflow-wrap:anywhere}}
    </style>
    <header><svg width="32" height="32" viewBox="0 0 32 32" fill="none"
    stroke="var(--green)" stroke-width="3"><circle cx="13" cy="13" r="11"/>
    <path d="M21 21l9 9M6 16l5-6 4 4 5-6"/></svg>
    <strong>Market Lens</strong><small>TERMINAL</small><span class="push"></span>
    <span class="online">●　Tryb lokalny</span></header>
    <div id="layout">
      <aside><h2>Obserwowane</h2><p>Lista jest pusta.</p></aside>
      <main><h1>Konfiguracja lokalna</h1>
        <section><h2>Notowania</h2><p>{prices}</p></section>
        <section><h2>Raporty SEC</h2><p>{reports}</p></section>
      </main>
      <article><h2>Asystent analizy</h2><p>{assistant}</p>
        <form><textarea disabled aria-label="Pytanie" placeholder="Brak dokumentów"></textarea>
        <button disabled aria-label="Wyślij">↑</button></form>
      </article>
    </div></html>"""
