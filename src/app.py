from pathlib import Path

import streamlit as st

from market_lens.config import Settings
from market_lens.storage import Store
from market_lens.ui import render, start_page


@st.cache_resource(show_spinner=False, on_release=Store.close)
def open_store(directory: Path) -> Store:
    return Store(directory)


settings = Settings()
store = open_store(settings.data_dir.resolve())
render(start_page(settings))
