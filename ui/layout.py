"""Shared navigation and presentation for MosaicPath."""

from html import escape

import streamlit as st

from catalog import ROOT, UPDATED, sources

GROUPS = (
    ("Beranda", (("home", "Beranda"),)),
    ("Eksplor Stream", (("mi", "Media Intelligence"), ("ott", "OTT & Product"))),
    ("Karier", (("career", "Career Explorer"), ("mobility", "Career Mobility"))),
    ("Persiapan", (("readiness", "Roadmap 12 minggu"), ("assessment", "Self-Assessment"))),
    ("Tentang Mosaic", (("mosaic", "Tentang Mosaic"),)),
    ("Sumber", (("research", "Sumber"),)),
)

ICONS = {
    "mi": '<circle cx="10" cy="10" r="5.2"/><path d="m14 14 5 5M8 10h4m-2-2v4"/>',
    "ott": '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m10 9 5 3-5 3z"/>',
    "mobility": '<circle cx="5" cy="6" r="2"/><circle cx="19" cy="6" r="2"/><path d="M5 8v3c0 2 2 2 4 2h6c2 0 4 0 4-2V8m-7 5v5m-2-2 2 2 2-2"/>',
    "research": '<path d="M4 19h16M6 16v-4m4 4V8m4 8V5m4 11V9"/>',
}


def icon(name):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'


def href(view="home", fragment=""):
    return f"?view={view}{fragment}"


def link(view, label, *, classes="", fragment="", active=False):
    current = ' aria-current="page"' if active else ""
    return f'<a class="{classes}" href="{href(view, fragment)}"{current}>{escape(label)}</a>'


def external(source_id, label="Lihat sumber ↗"):
    source = sources()[source_id]
    return f'<a class="mp-source" href="{escape(source["url"], quote=True)}" target="_blank" rel="noopener noreferrer">{escape(label)}</a>'


def shell(view):
    st.html(ROOT / "ui" / "theme.css")
    items = []
    for label, pages in GROUPS:
        active = any(key == view for key, _ in pages)
        if len(pages) == 1:
            items.append(link(pages[0][0], label, active=active))
            continue
        children = "".join(link(key, name, active=key == view) for key, name in pages)
        active_class = "mp-active" if active else ""
        items.append(f'<details class="mp-group"><summary class="{active_class}">{label} <span aria-hidden="true">⌄</span></summary><div>{children}</div></details>')
    menus = "".join(items)
    st.html(
        f'<header class="mp-header"><div class="mp-nav-inner">'
        f'<a class="mp-brand" href="{href()}"><span aria-hidden="true" class="mp-mark"><i></i><i></i><i></i><i></i></span>Mosaic<span>Path</span></a>'
        f'<nav class="mp-nav" aria-label="Navigasi utama">{menus}</nav>'
        f'<details class="mp-mobile"><summary>Menu <span aria-hidden="true">☰</span></summary><nav aria-label="Navigasi utama seluler">{menus}</nav></details>'
        '</div></header>'
    )


def heading(label, title, summary):
    st.html(f'<div class="mp-page-heading"><p class="mp-eyebrow">{escape(label)}</p>'
            f'<h1>{escape(title)}</h1><p>{escape(summary)}</p></div>')


def footer():
    st.html(
        '<footer class="mp-footer"><div><strong>Mosaic × POLAR Lab</strong>'
        '<span>Panduan karier Produksi Media UI 25/26</span></div>'
        f'<div>{external("S47", "Instagram ↗")}{external("S46", "Materi TWTW ↗")}'
        f'<span>Riset diperbarui {UPDATED}</span></div></footer>'
    )
