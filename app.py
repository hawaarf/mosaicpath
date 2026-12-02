"""Streamlit entrypoint for the MosaicPath career guide."""

import streamlit as st

from ui import audio, views
from ui.layout import footer, shell

PAGES = {
    "home": ("Beranda", views.home),
    "mi": ("Media Intelligence", views.media_intelligence),
    "ott": ("OTT & Product", views.ott),
    "career": ("Career Explorer", views.career_explorer),
    "mobility": ("Career Mobility", views.mobility),
    "readiness": ("Roadmap 12 minggu", views.readiness),
    "assessment": ("Self-Assessment", views.assessment),
    "mosaic": ("Mosaic in Action", views.mosaic),
    "research": ("Research Library", views.research_library),
}

view = st.query_params.get("view", "home")
if view not in PAGES:
    view = "home"
title, render = PAGES[view]
st.set_page_config(page_title=f"{title} · MosaicPath", page_icon="🟣", layout="wide")
shell(view)
render()
footer()
audio.render()
