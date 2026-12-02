"""Plotly figures and an accessible source table, backed by metrics.json."""

import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from html import escape

from catalog import records
from ui.layout import external

STATUS = {
    "survey": "Survei",
    "survey_expectation": "Ekspektasi responden",
    "estimate": "Estimasi",
    "forecast": "Proyeksi",
    "measured": "Pengukuran",
    "historical": "Historis",
    "reported": "Dilaporkan",
    "simulation": "Sintetis",
}

METRICS = {
    "digitalization": ("Ekspektasi dampak digitalisasi", "Porsi pemberi kerja responden WEF yang memperkirakan akses digital akan mengubah bisnis mereka hingga 2030."),
    "skills": ("Keterampilan dan perubahan kerja", "Kedua angka menjawab pertanyaan berbeda dalam riset WEF. Baca definisi pada setiap baris."),
    "internet": ("Penetrasi internet Indonesia", "Dua tahun survei APJII. Angka menggambarkan akses internet."),
    "internet_users": ("Pengguna internet Indonesia", "Jumlah pengguna yang dilaporkan pada survei APJII."),
    "digital_economy": ("GMV ekonomi digital Indonesia", "Online media merupakan bagian dari GMV ekonomi digital. Angka GMV mengukur nilai transaksi bruto."),
    "jobs_us": ("Proyeksi okupasi terkait di AS", "Proyeksi BLS adalah konteks untuk pekerjaan terkait di AS pada 2025–2035. Data Indonesia memakai sumber lain."),
    "global_ott": ("Pendapatan OTT global", "Seri PwC menunjukkan pendapatan OTT global dalam dolar AS."),
    "streaming_us": ("Porsi streaming dari waktu menonton TV di AS", "Nielsen mengukur konsumsi TV di AS pada bulan yang disebutkan."),
    "id_ott_revenue": ("Pendapatan OTT Indonesia", "Angka 2030 adalah proyeksi riset pasar. Perhatikan perbedaan status tiap periode."),
    "id_ott_subscribers": ("Langganan OTT Indonesia", "Jumlah subscription dapat mencakup lebih dari satu langganan dari orang yang sama."),
    "sea_vod": ("Premium VOD Asia Tenggara", "Cakupan MPA adalah layanan premium VOD di pasar yang dicantumkan."),
    "vidio": ("Vidio dalam riset pasar MPA", "Pelanggan berbayar dan engagement mengukur hal berbeda dan disajikan terpisah."),
    "mi_sim": ("Distribusi sentimen dalam 500 mention", "Simulasi portofolio. Distribusi dari satu kumpulan mention sintetis."),
    "ott_sim": ("Funnel pelanggan streaming", "Empat tahap dari cohort pengguna sintetis yang sama."),
}


def number(value):
    return f"{value:,}".replace(",", "_").replace(".", ",").replace("_", ".")


def status_name(row):
    return STATUS.get(row["status"], row["status"].replace("_", " ").capitalize())


def display_value(row):
    return f"{number(row['value'])}{row['unit']}" if row["unit"] == "%" else f"{number(row['value'])} {row['unit']}"


def hover(row):
    return "<br>".join(escape(str(x)) for x in (
        row["label"], display_value(row), row["period"], row["geography"], status_name(row), row["source_id"] or "Latihan MosaicPath",
    ))


def figure(chart_id, rows):
    fig = go.Figure()
    if chart_id == "ott_sim":
        fig.add_funnel(
            y=[x["label"] for x in rows], x=[x["value"] for x in rows],
            text=[display_value(x) for x in rows], textinfo="text",
            customdata=[hover(x) for x in rows], hovertemplate="%{customdata}<extra></extra>",
            marker_color=["#42166f", "#592395", "#7340a4", "#9254de"], textfont_color="white",
        )
    elif chart_id == "mi_sim":
        for x, color in zip(rows, ["#592395", "#8551b7", "#a162d8"], strict=True):
            fig.add_bar(name=x["label"], y=["Mention"], x=[x["value"]], orientation="h",
                        marker_color=color, text=[display_value(x)], textposition="inside",
                        customdata=[hover(x)], hovertemplate="%{customdata}<extra></extra>")
        fig.update_layout(barmode="stack", legend={"orientation": "h", "y": -.2})
        fig.update_xaxes(rangemode="tozero")
    else:
        horizontal = chart_id in {"digitalization", "skills", "jobs_us"}
        labels = [x["label"] + (" · Proyeksi" if x["status"] == "forecast" else "") for x in rows]
        values = [x["value"] for x in rows]
        forecast = [x["status"] == "forecast" for x in rows]
        marker = {"color": ["#d9bbf5" if flag else "#592395" for flag in forecast],
                  "pattern": {"shape": ["/" if flag else "" for flag in forecast]},
                  "line": {"color": "#592395", "width": 1}}
        fig.add_bar(**({"x": values, "y": labels, "orientation": "h"} if horizontal else {"x": labels, "y": values}),
                    marker=marker, text=[display_value(x) for x in rows], textposition="outside",
                    cliponaxis=False, customdata=[hover(x) for x in rows], hovertemplate="%{customdata}<extra></extra>")
        if horizontal:
            fig.update_xaxes(range=[0, max(values) * 1.3], gridcolor="#eee6f5")
            fig.update_yaxes(autorange="reversed")
        else:
            fig.update_yaxes(range=[0, max(values) * 1.25], gridcolor="#eee6f5")
    fig.update_layout(
        height=300 if chart_id not in {"mi_sim", "jobs_us"} else (220 if chart_id == "mi_sim" else 365),
        template="plotly_white", font={"color": "#241630", "family": "Arial, sans-serif"},
        margin={"t": 28, "b": 45, "l": 12, "r": 28},
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
    )
    fig.update_xaxes(automargin=True, fixedrange=True)
    fig.update_yaxes(automargin=True, fixedrange=True)
    return fig


def show(chart_id):
    rows = [r for r in records("metrics") if r["chart_id"] == chart_id]
    title, meaning = METRICS[chart_id]
    st.subheader(title)
    st.caption(meaning)
    units = {r["unit"] for r in rows}
    if len(units) == 1:
        st.plotly_chart(figure(chart_id, rows), width="stretch", config={"displayModeBar": False}, key=f"chart-{chart_id}")
    else:
        for column, row in zip(st.columns(len(rows)), rows, strict=True):
            column.metric(row["label"], display_value(row))
    with st.expander("Tabel data dan catatan"):
        st.dataframe(pd.DataFrame([{
            "Metrik": row["label"], "Nilai": display_value(row), "Periode": row["period"],
            "Wilayah": row["geography"], "Status": status_name(row), "Catatan": row["note"],
            "Sumber": row["source_id"] or "Latihan MosaicPath",
        } for row in rows]), hide_index=True)
    ids = list(dict.fromkeys(row["source_id"] for row in rows if row["source_id"]))
    links = [external(sid, f"Lihat sumber {sid} ↗") for sid in ids]
    if not links:
        chapter = "3.7" if chart_id == "mi_sim" else "4.8"
        links = [f'<a class="mp-source" href="?view=research&amp;section={chapter}">Lihat sumber simulasi</a>']
    st.html("<p class='mp-meta'>" + " · ".join(links) + "</p>")
