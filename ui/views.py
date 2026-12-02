"""Public pages and interactive exploration tools."""

from html import escape
import re

import pandas as pd
import streamlit as st

from catalog import UPDATED, markdown, records, section, sources, table
from ui import charts
from ui.layout import external, heading, href, icon, link

CAREER_LABELS = {"MI": "Media Intelligence", "OTT": "OTT & Product"}
QUESTIONS = (
    ("Apa yang paling sering bikin kamu penasaran?", "Pola dalam berita dan opini publik", "Alasan pengguna memilih atau meninggalkan fitur"),
    ("Jenis data apa yang ingin kamu pelajari?", "Berita, percakapan publik, dan sumber resmi", "Event app, cohort, dan katalog konten"),
    ("Masalah mana yang ingin kamu pecahkan?", "Sinyal risiko reputasi yang mulai muncul", "Pengguna baru yang gagal menemukan tontonan"),
    ("Output mana yang ingin kamu buat?", "Brief isu dan dashboard percakapan", "PRD, wireframe, dan rencana eksperimen"),
    ("Dengan siapa kamu ingin bekerja?", "Tim komunikasi, peneliti, atau stakeholder kebijakan", "Tim produk, desain, engineering, atau konten"),
    ("Apa langkah awalmu saat menemui masalah?", "Verifikasi sumber dan bandingkan narasi", "Petakan user journey dan cari titik pengguna berhenti"),
    ("Proyek mana yang ingin kamu coba?", "Monitor reputasi atau petakan kompetitor", "Uji onboarding atau teliti performa katalog"),
    ("Keterampilan apa yang ingin kamu latih dulu?", "Pencarian Boolean, validasi dan penulisan insight", "SQL event, wawancara pengguna dan prioritas produk"),
)


def read_section(prefix):
    _, body = section(prefix)
    st.markdown(markdown(body))


def detail(prefix, label=None):
    title, body = section(prefix)
    with st.expander(label or title):
        st.markdown(markdown(body))


def home():
    orbit = [
        ("mi", "Media Intelligence", "Research & Analytics"),
        ("ott", "OTT & Product", "Digital Products"),
        ("mobility", "Career Mobility", "Explore possibilities"),
        ("research", "Industry Insights", "Data & riset"),
    ]
    floats = "".join(
        f'<a class="mp-float" href="{href(key)}">{icon(key)}<span>{escape(title)}<small>{escape(subtitle)}</small></span></a>'
        for key, title, subtitle in orbit
    )
    st.html(f'''
        <section class="mp-hero">
          <div>
            <p class="mp-eyebrow">Mosaic × POLAR Lab</p>
            <h1>Your future<br>goes beyond<br><em>media production.</em></h1>
            <p class="mp-lead">Jelajahi Media Intelligence dan OTT &amp; Product. Temukan cara memakai data, riset, dan teknologi untuk membuka lebih banyak pilihan karier.</p>
            <div class="mp-actions">
              {link("career", "Eksplor Karier ↗", classes="mp-button mp-primary")}
              <a class="mp-button" href="#dua-stream">Kenali Dua Stream ↓</a>
            </div>
          </div>
          <aside class="mp-orbit" aria-label="Jalur eksplorasi">
            <div class="mp-orbit-center"><span><small>MosaicPath</small>Find Your<br>Path</span></div>
            {floats}
          </aside>
        </section>
        <section id="dua-stream">
          <h2 class="mp-section-title">Dua stream, banyak kemungkinan karier.</h2>
          <div class="mp-grid">
            <article class="mp-card mp-stream">
              <span class="mp-icon">{icon("mi")}</span><div class="mp-card-kicker">Engineer</div>
              <h3>Media Intelligence</h3><p>Ubah berita, opini publik, dan data pasar menjadi informasi yang bisa dipakai untuk mengambil keputusan.</p>
              <ul><li>Brief reputasi</li><li>Dashboard social listening</li><li>Peta kompetitor</li></ul>
              {link("mi", "Eksplor Media Intelligence →", classes="mp-button")}
            </article>
            <article class="mp-card mp-stream">
              <span class="mp-icon">{icon("ott")}</span><div class="mp-card-kicker">PM</div>
              <h3>OTT &amp; Product</h3><p>Pahami cara audiens menemukan tontonan dan bantu tim menentukan keputusan produk, konten, dan pertumbuhan.</p>
              <ul><li>Product requirements document</li><li>Dashboard funnel</li><li>Rencana eksperimen</li></ul>
              {link("ott", "Eksplor OTT & Product →", classes="mp-button")}
            </article>
          </div>
          <p class="mp-section-copy">Engineer dan PM adalah nama stream di Mosaic. Cek tanggung jawab dan keterampilan tiap jabatan saat mengeksplorasi karier.</p>
        </section>''')
    chosen = {
        "m06": "Penetrasi internet",
        "m01": "Pemberi kerja yang mengantisipasi dampak digitalisasi",
        "m08": "GMV ekonomi digital",
        "m21": "Pendapatan OTT",
    }
    metrics = {row["id"]: row for row in records("metrics")}
    cards = []
    for row_id, title in chosen.items():
        row = metrics[row_id]
        value = escape(charts.display_value(row))
        if row_id == "m08":
            value = "≈ " + value
        meta = " · ".join(escape(x) for x in (row["geography"], row["period"], charts.status_name(row)))
        cards.append(f'<article class="mp-card"><h3>{title}</h3><span class="mp-value">{value}</span>'
                     f'<span class="mp-meta">{meta}</span>{external(row["source_id"])}</article>')
    st.html('<section><h2 class="mp-section-title">Kenapa ini relevan?</h2><div class="mp-grid mp-grid-4">'
            + "".join(cards) + '</div><p class="mp-section-copy">Internet dan layanan digital memperluas konteks kerja media. '
            'Keterampilan seperti analisis data dan pemahaman audiens dapat dipakai lintas industri.</p></section>')
    st.html('<section class="mp-band"><div><h2>Temukan jalur yang cocok untukmu</h2>'
            '<p>Mulai dari delapan pertanyaan tentang minat dan cara kerjamu.</p></div>'
            + link("assessment", "Mulai refleksi →", classes="mp-button mp-primary") + "</section>")


def display_cases(stream):
    for case in records("cases"):
        if case["stream"] != stream:
            continue
        with st.expander(case["title"]):
            for field, label in (
                ("problem", "Situasi"), ("documented_action", "Tindakan terdokumentasi"),
                ("reported_result", "Hasil yang dilaporkan"), ("limitations", "Keterbatasan"),
                ("portfolio_application", "Latihan portofolio"),
            ):
                if case[field]:
                    st.markdown(f"**{label}**  \n{case[field]}")
            st.html(" · ".join(external(sid, f"Lihat sumber {sid} ↗") for sid in case["source_ids"]))


def stream_page(stream):
    is_mi = stream == "MI"
    if is_mi:
        heading("Engineer · Media Intelligence", "Pahami informasi. Bantu bisnis mengambil keputusan.",
                "Bayangkan ribuan berita dan komentar masuk tiap minggu. Pekerjaan MI membantu tim menentukan isu mana yang perlu dicek, mengapa isu itu penting, dan siapa yang perlu bertindak.")
    else:
        heading("PM · OTT & Product", "Pahami audiens. Bentuk pengalaman menonton.",
                "Pelajari bagaimana platform streaming mempertemukan audiens dengan konten dan memakai riset produk untuk menentukan prioritas.")
    overview, roles, cases, metrics, practice = st.tabs([
        "Cara kerja", "Roles & bukti", "Studi kasus", "Data industri", "Latihan & KPI",
    ])
    with overview:
        read_section("3.1" if is_mi else "4.1")
        if is_mi:
            st.subheader("Dari pertanyaan bisnis ke rekomendasi")
            for index, (stage, activity, output) in enumerate(table("3.2"), 1):
                with st.expander(f"{index}. {stage}"):
                    st.write(activity)
                    st.markdown(f"**Hasil kerja** · {output}")
            detail("3.2", "Lihat alur lengkap dan contoh rutinitas")
            detail("3.5", "Teknologi dan alat kerja")
        else:
            st.subheader("Model bisnis OTT")
            for model, revenue, jobs in table("4.2"):
                with st.expander(model):
                    st.write(revenue)
                    st.markdown(f"**Pekerjaan yang muncul** · {jobs}")
            detail("4.2", "Biaya dan model bisnis")
    with roles:
        st.subheader("Tempat dan fungsi kerja")
        detail("3.3" if is_mi else "4.5", "Lihat departemen, fungsi dan output")
        st.caption(f"Contoh posting terdokumentasi dalam riset {UPDATED}. Tautan bisa kedaluwarsa.")
        for role in records("roles"):
            if role["stream"] != stream or not role["evidence_source_ids"]:
                continue
            with st.expander(role["title"]):
                st.markdown(markdown(role["description"]))
                st.html(" · ".join(external(sid) for sid in role["evidence_source_ids"]))
        st.html(link("career", "Cari role lainnya →", classes="mp-button mp-primary"))
    with cases:
        display_cases(stream)
    with metrics:
        chart_ids = (
            ("digitalization", "internet", "internet_users", "skills", "digital_economy", "jobs_us")
            if is_mi else ("global_ott", "streaming_us", "sea_vod", "id_ott_revenue", "id_ott_subscribers", "vidio")
        )
        selected = st.selectbox("Pilih topik data", chart_ids, format_func=lambda item: charts.METRICS[item][0], key=f"metrics-{stream}")
        charts.show(selected)
        if not is_mi:
            detail("4.3", "Baca konteks global dan regional")
            detail("4.4", "Baca konteks Indonesia")
    with practice:
        charts.show("mi_sim" if is_mi else "ott_sim")
        read_section("3.7" if is_mi else "4.8")
        detail("3.8" if is_mi else "4.9", "Glosarium dan cara membaca KPI")
        if not is_mi:
            st.caption("Contoh simulasi · 800 first play ÷ 2.000 signup = 40% activation pada cohort yang sama.")
        st.html(link("readiness", "Lanjut ke roadmap →", classes="mp-button"))


def media_intelligence():
    stream_page("MI")


def ott():
    stream_page("OTT")


SYNONYMS = (
    ("pr", "public relations", "komunikasi", "communications", "reputation", "reputasi"),
    ("listening", "monitoring", "pantau", "sentiment", "sentimen"),
    ("konten", "content", "catalog", "katalog", "curation"),
    ("bertumbuh", "growth", "retention", "retensi", "crm"),
    ("produk", "product", "apm", "pm"),
)
FILTER_KEYS = ("career-query", "career-stream", "career-department", "career-industry", "career-proximity", "career-evidence", "career-page")


def clear_state(keys):
    for key in keys:
        st.session_state.pop(key, None)


def match_role(role, query):
    haystack = " ".join([
        role["title"], role["description"], role["department"], *role["skills"],
        *role["outputs"], *role["skill_gaps"], *role["industries"],
    ]).casefold()
    for word in query.casefold().split():
        candidates = next((group for group in SYNONYMS if word in group), (word,))
        if not any(re.search(r"(?<!\w)" + re.escape(term) + (r"(?!\w)" if len(term) < 4 else ""), haystack) for term in candidates):
            return False
    return True


def career_explorer():
    heading("Karier", "Career Explorer", "Cari pekerjaan berdasarkan jenis masalah, fungsi kerja, dan keterampilan yang ingin kamu bangun.")
    roles = records("roles")
    st.button("Reset filter", on_click=clear_state, args=(FILTER_KEYS,))
    query = st.text_input("Cari role atau keterampilan", placeholder="Coba PR, content, growth, atau SQL", key="career-query")
    cols = st.columns(3)
    stream = cols[0].selectbox("Stream", ["Semua", "MI", "OTT"], key="career-stream")
    choices = [r for r in roles if stream == "Semua" or r["stream"] == stream]
    department = cols[1].selectbox("Departemen", ["Semua", *sorted({r["department"] for r in roles})], key="career-department")
    industry = cols[2].selectbox("Industri", ["Semua", *sorted({i for r in roles for i in r["industries"]})], key="career-industry")
    cols = st.columns(2)
    proximity = cols[0].selectbox("Kedekatan", ["Semua", *sorted({r["proximity"] for r in roles})], key="career-proximity")
    evidence = cols[1].selectbox("Jenis bukti", ["Semua", *sorted({r["evidence_type"] for r in roles})], key="career-evidence")
    filtered = [
        r for r in choices
        if (department == "Semua" or r["department"] == department)
        and (industry == "Semua" or industry in r["industries"])
        and (proximity == "Semua" or r["proximity"] == proximity)
        and (evidence == "Semua" or r["evidence_type"] == evidence)
        and match_role(r, query)
    ]
    st.caption(f"{len(filtered)} hasil · Kedekatan menggambarkan irisan keterampilan. Industri menunjukkan konteks eksplorasi.")
    if not filtered:
        st.info("Belum ada role yang cocok. Coba ubah filter.")
        return
    page_size = 12
    last = (len(filtered) - 1) // page_size + 1
    if st.session_state.get("career-page", 1) > last:
        st.session_state["career-page"] = 1
    page = st.selectbox("Halaman hasil", range(1, last + 1), key="career-page") if last > 1 else 1
    for role in filtered[(page - 1) * page_size : page * page_size]:
        with st.expander(f"{role['title']} · {role['stream']}"):
            st.caption(f"{role['department']} · {role['proximity']} · {role['evidence_type']}")
            st.markdown(markdown(role["description"]))
            for field, label in (
                ("outputs", "Output"), ("skills", "Keterampilan"), ("skill_gaps", "Yang perlu dipelajari"), ("industries", "Industri untuk dieksplorasi"),
            ):
                if role[field]:
                    st.markdown(markdown(f"**{label}** · " + " · ".join(role[field])))
            st.caption(f"Riset bagian {role['research_section']} · {role['last_checked']}")
            if role["evidence_source_ids"]:
                st.html(" · ".join(external(sid, f"Lihat sumber {sid} ↗") for sid in role["evidence_source_ids"]))


def mobility():
    heading("Karier", "Career Mobility", "Lihat keterampilan yang bisa dibawa dari MI atau OTT, lalu pilih cara membuktikannya di bidang baru.")
    transitions = records("transitions")
    for stream, tab in zip(("MI", "OTT"), st.tabs(["Dari Media Intelligence", "Dari OTT & Product"]), strict=True):
        with tab:
            candidates = [r for r in transitions if r["from_role"] == stream]
            roles = {r["to_role"]: r for r in candidates}
            target = st.selectbox("Pilih tujuan karier", list(roles), key=f"mobility-{stream}")
            row = roles[target]
            st.subheader(f"{stream} → {target}")
            st.caption(f"Kedekatan · {row['proximity']} · Riset bagian {row['research_section']}")
            st.markdown(f"**Keterampilan yang dibawa** · {row['transfer']}")
            st.markdown(f"**Keterampilan tambahan dan bukti** · {' · '.join(row['skill_gaps'])}")
    st.subheader("Bandingkan dua tujuan")
    catalog = {f"{r['from_role']} → {r['to_role']}": r for r in transitions}
    for index, col in enumerate(st.columns(2)):
        with col:
            target = st.selectbox(f"Tujuan {index + 1}", list(catalog), index=(0 if index == 0 else 10), key=f"compare-{index}")
            row = catalog[target]
            st.caption(row["proximity"])
            st.markdown(f"**Cara kerja dan keterampilan** · {row['transfer']}")
            st.markdown(f"**Fokus belajar dan contoh output** · {' · '.join(row['skill_gaps'])}")
    detail("5.3", "Lihat contoh lintas industri")


def readiness():
    heading("Persiapan", "Roadmap 12 minggu", "Bangun dasar, kerjakan satu proyek, dan latihan menjelaskan hasilmu untuk magang.")
    for index, tab in enumerate(st.tabs(["Media Intelligence", "OTT & Product"]), 1):
        with tab:
            for row, milestones in enumerate(table("6.1"), 1):
                with st.expander(f"Minggu {milestones[0]}", expanded=row == 1):
                    st.write(milestones[index])
                    st.checkbox("Selesai", key=f"roadmap-{index}-{row}")
    st.caption("Checklist berlaku selama sesi Streamlit ini.")
    st.subheader("Portofolio")
    for title, output, rubric in table("6.2"):
        with st.expander(title):
            st.markdown(f"**Deliverable** · {output}")
            st.markdown(f"**Tunjukkan kualitas dengan** · {rubric}")
            st.caption("Susun masalah → data → metode → insight → rekomendasi → batasan → langkah berikutnya.")
    detail("6.3", "CV, kata kunci lowongan dan latihan interview")
    detail("6.4", "Penggunaan AI dan etika data")


def assessment():
    heading("Persiapan", "Self-Assessment", "Delapan pertanyaan untuk merefleksikan minat. A memberi satu poin MI, B satu poin OTT, dan C masing-masing 0,5. Selisih di bawah dua poin mengarah ke kedua stream.")
    keys = tuple(f"question-{i}" for i in range(len(QUESTIONS)))
    st.button("Ulangi dari awal", on_click=clear_state, args=((*keys, "assessment-result"),))
    with st.form("refleksi"):
        answers = []
        for i, (question, a, b) in enumerate(QUESTIONS):
            options = {"A": a, "B": b, "C": "Keduanya atau belum tahu"}
            answers.append(st.radio(
                f"{i + 1}. {question}", list(options), index=None,
                format_func=lambda choice, labels=options: f"{choice} · {labels[choice]}", key=keys[i],
            ))
        submitted = st.form_submit_button("Lihat hasil", type="primary")
    if submitted:
        if None in answers:
            st.warning("Jawab kedelapan pertanyaan untuk melihat hasil.")
            return
        points = (answers.count("A") + answers.count("C") * .5, answers.count("B") + answers.count("C") * .5)
        st.session_state["assessment-result"] = points
    if "assessment-result" not in st.session_state:
        return
    mi, ott = st.session_state["assessment-result"]
    result = "Eksplor kedua stream" if abs(mi - ott) < 2 else ("Coba Media Intelligence lebih dulu" if mi > ott else "Coba OTT & Product lebih dulu")
    st.subheader(result)
    st.caption(f"MI {mi:g} dari 8 · OTT {ott:g} dari 8")
    if mi > ott and abs(mi - ott) >= 2:
        recommendations = ["Tangkap satu isu publik dan buat brief dengan sumber terverifikasi.", "Coba latihan sentimen dan buat satu rekomendasi yang bisa diuji."]
    elif ott > mi and abs(mi - ott) >= 2:
        recommendations = ["Petakan jalur pengguna dari signup sampai pertama menonton.", "Susun eksperimen onboarding dengan metrik activation dan guardrail."]
    else:
        recommendations = ["Bandingkan brief isu MI dan rancangan eksperimen OTT.", "Coba satu proyek gabungan dengan opini publik dan hipotesis produk."]
    for item in recommendations:
        st.markdown(f"- {item}")
    st.html(f'<div class="mp-actions">{link("mi", "Eksplor MI", classes="mp-button")}'
            f'{link("ott", "Eksplor OTT", classes="mp-button")}</div>')


def mosaic():
    heading("Mosaic × POLAR Lab", "Mosaic in Action", "Kegiatan dan contoh pengalaman anggota dalam materi TWTW Produksi Media UI.")
    activities = (
        ("KPI Metrics", "Merumuskan metrik dan menafsirkannya sesuai tujuan."),
        ("Data visualization", "Menjelaskan temuan dengan grafik dan dashboard, termasuk Tableau."),
        ("Gamification", "Mempelajari mekanisme partisipasi dan pengalaman pengguna."),
        ("OTT market & benchmark", "Membaca data pasar, tren dan posisi platform streaming."),
        ("NLP & Cloud Computing", "Mengenal pengolahan bahasa dan infrastruktur cloud."),
        ("Kunjungan dan pengabdian", "Materi mencatat kunjungan ke Vidio, Netflix, Tokopedia, serta pengabdian bersama Vidio."),
    )
    cards = "".join(f'<article class="mp-card"><h3>{escape(title)}</h3><p>{escape(body)}</p></article>' for title, body in activities)
    st.html(f'<div class="mp-grid">{cards}</div>')
    detail("07.", "Ringkasan pengalaman anggota dan materi rujukan")
    st.html(f'{external("S46", "Buka materi TWTW ↗")} <span class="mp-meta">Akses Drive dapat dibatasi.</span> '
            f'· {external("S47", "Instagram Mosaic ↗")}')


def source_meta(sid):
    number = int(sid[1:])
    if number in {46, 47}:
        return "Mosaic", "Indonesia", "Internal / komunitas"
    if 14 <= number <= 20 or 29 <= number <= 39:
        region = "Internasional" if number in {33, 34, 35} else "Indonesia"
        return ("MI" if number <= 20 else "OTT"), region, "Posting pekerjaan"
    if number in {21, 41, 44}:
        return ("MI" if number == 21 else "OTT"), ("Internasional" if number == 41 else "Indonesia"), "Studi kasus / publikasi perusahaan"
    if number in {22, 40, 45}:
        stream = "MI" if number == 22 else ("OTT" if number == 40 else "Lintas stream")
        return stream, ("Internasional" if number == 40 else "Indonesia"), "Panduan / regulasi"
    if 23 <= number <= 28 or number in {42, 43}:
        return "OTT", ("Indonesia" if number in {27, 28} else "Internasional"), "Laporan / data"
    return ("MI" if 8 <= number <= 13 else "Lintas stream"), ("Indonesia" if 5 <= number <= 7 else "Internasional"), "Laporan / data"


def research_library():
    heading("Sumber", "Research Library", "Telusuri laporan industri, posting pekerjaan, studi kasus, dan materi Mosaic yang dipakai dalam panduan ini.")
    selected_section = st.query_params.get("section")
    if selected_section in {"3.7", "4.8"}:
        st.subheader(section(selected_section)[0])
        read_section(selected_section)
    catalog = []
    for source_id, source in sources().items():
        stream, geography, category = source_meta(source_id)
        periods = list(dict.fromkeys(r["period"] for r in records("metrics") if r["source_id"] == source_id))
        catalog.append({
            "ID": source_id, "Judul": source["title"], "Stream": stream, "Wilayah": geography,
            "Jenis": category, "Periode pada grafik": " · ".join(periods), "Sumber": source["url"],
        })
    query = st.text_input("Cari sumber", placeholder="Coba S14, Netflix, atau APJII")
    filters = {}
    for col, field in zip(st.columns(3), ("Stream", "Wilayah", "Jenis"), strict=True):
        filters[field] = col.selectbox(field, ["Semua", *sorted({row[field] for row in catalog})], key=f"research-{field}")
    filtered = [
        row for row in catalog
        if query.strip().casefold() in f"{row['ID']} {row['Judul']} {row['Sumber']}".casefold()
        and all(value == "Semua" or row[field] == value for field, value in filters.items())
    ]
    st.caption(f"{len(filtered)} dari {len(catalog)} sumber · Pembaruan riset {UPDATED}")
    if filtered:
        st.dataframe(pd.DataFrame(filtered), hide_index=True, column_config={
            "Sumber": st.column_config.LinkColumn("Sumber", display_text="Buka ↗"),
        })
    else:
        st.info("Belum ada sumber yang cocok. Coba ubah kata kunci atau filter.")
    st.subheader("Baca riset lengkap")
    for i in range(1, 10):
        detail(f"{i:02d}.")
