"""MosaicPath public career guide."""

import streamlit as st

from catalog import ROOT
from ui import audio
from ui.views import render_guide

st.set_page_config(page_title="MosaicPath · Panduan Karier Media", page_icon="🟣", layout="wide")
st.html(ROOT / "ui" / "theme.css")
render_guide(st.query_params.get("view"))
audio.render()
