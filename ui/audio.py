"""One browser audio player, kept across Streamlit reruns."""

import streamlit as st

from catalog import ROOT


def render():
    if not (ROOT / "static" / "mosaic-theme.mp3").is_file():
        return
    st.html(ROOT / "ui" / "audio.html", unsafe_allow_javascript=True)
