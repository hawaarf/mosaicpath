"""The five chapters of the MosaicPath guide."""

import streamlit as st

from catalog import ROOT, UPDATED
from ui.data_views import chapter_data
from ui.layout import external

CHAPTERS = (
    (
        "dua-jalur", "Kenali dua jalur",
        "Mulai dari pertanyaan yang dikerjakan setiap jalur dan hasil yang biasanya mereka buat.",
        """
        <div class="mp-compare">
          <div>
            <p class="mp-label">Engineer di Mosaic</p>
            <h3>Media Intelligence</h3>
            <p>MI membantu tim memahami apa yang terjadi di luar perusahaan. Bahannya bisa berupa berita, percakapan di media sosial, atau informasi tentang pesaing.</p>
            <dl>
              <dt>Pertanyaan sehari-hari</dt><dd>Keluhan apa yang paling sering muncul dan perlu ditindaklanjuti?</dd>
              <dt>Hasil kerja</dt><dd>Ringkasan isu, dashboard percakapan, atau laporan kompetitor.</dd>
            </dl>
          </div>
          <div>
            <p class="mp-label">PM di Mosaic</p>
            <h3>OTT &amp; Product</h3>
            <p>OTT adalah layanan yang menyalurkan tayangan lewat internet, seperti Vidio atau Netflix. Di jalur ini, kamu belajar cara platform mengelola konten dan memperbaiki pengalaman menonton.</p>
            <dl>
              <dt>Pertanyaan sehari-hari</dt><dd>Di langkah mana penonton baru kesulitan menemukan tontonan?</dd>
              <dt>Hasil kerja</dt><dd>Rencana fitur, laporan performa konten, atau rancangan eksperimen.</dd>
            </dl>
          </div>
        </div>
        <p class="mp-note">Engineer dan PM adalah nama jalur belajar di Mosaic. Pilihan jabatan di masing-masing jalur ada di bagian karier.</p>
        """,
    ),
    (
        "cara-kerja", "Pahami cara kerjanya",
        "Kedua jalur memakai data untuk mengambil keputusan. Yang berbeda adalah pertanyaan dan data yang dipakai.",
        """
        <h3>Media Intelligence mengikuti isu dari sumbernya</h3>
        <ol class="mp-actions-list">
          <li><strong>Tentukan yang ingin diketahui.</strong> Pilih isu, periode, dan sumber yang relevan.</li>
          <li><strong>Periksa dan kelompokkan temuan.</strong> Hapus berita duplikat, cek konteks, lalu cari tema yang berulang.</li>
          <li><strong>Tulis rekomendasi.</strong> Ringkas apa yang terjadi, buktinya, dan siapa yang perlu menindaklanjuti.</li>
        </ol>
        <p class="mp-gloss"><strong>Istilah yang sering muncul</strong> · <em>Media monitoring</em> memantau pemberitaan. <em>Social listening</em> membaca pola percakapan publik.</p>

        <h3>OTT &amp; Product mengikuti perjalanan pengguna</h3>
        <ol class="mp-actions-list">
          <li><strong>Petakan langkah penonton.</strong> Lihat apa yang terjadi saat orang mendaftar, mencari judul, lalu mulai menonton.</li>
          <li><strong>Cari bagian yang menyulitkan.</strong> Gabungkan data penggunaan dengan masukan penonton.</li>
          <li><strong>Uji perbaikan.</strong> Pilih perubahan kecil, tentukan ukuran keberhasilannya, lalu lihat apakah pengalaman menonton membaik.</li>
        </ol>
        <p class="mp-gloss"><strong>Istilah yang sering muncul</strong> · <em>Funnel</em> menunjukkan berapa orang yang lanjut di tiap langkah. <em>Retensi</em> mengukur berapa orang yang kembali dalam periode tertentu.</p>
        """,
    ),
    (
        "pilihan-karier", "Lihat pilihan karier",
        "Cocokkan jenis pekerjaan dengan hal yang ingin kamu kerjakan. Pakai nama perannya sebagai kata kunci saat mencari magang.",
        """
        <div class="mp-careers">
          <div>
            <h3>Dari Media Intelligence</h3>
            <dl>
              <dt>Media Monitoring Analyst</dt><dd>Merangkum pemberitaan dan menandai isu yang perlu dipantau tim komunikasi.</dd>
              <dt>Social Listening Analyst</dt><dd>Mengelompokkan percakapan publik agar tim merek paham keluhan dan masukan pelanggan.</dd>
              <dt>Market Intelligence Analyst</dt><dd>Membandingkan pasar dan pesaing untuk membantu tim strategi melihat peluang.</dd>
            </dl>
          </div>
          <div>
            <h3>Dari OTT &amp; Product</h3>
            <dl>
              <dt>Content Analyst</dt><dd>Membaca performa judul dan memberi masukan tentang katalog.</dd>
              <dt>Content Operations</dt><dd>Memeriksa informasi judul, jadwal, dan kualitas tayangan sebelum terbit.</dd>
              <dt>Product Analyst</dt><dd>Mengukur cara orang memakai fitur dan membantu tim membaca hasil eksperimen.</dd>
              <dt>Product Manager</dt><dd>Menentukan perbaikan yang perlu diprioritaskan bersama tim desain dan teknologi.</dd>
            </dl>
          </div>
        </div>
        <p class="mp-note"><strong>Keahlian ini bisa dibawa ke bidang lain.</strong> Riset audiens berguna di agensi, tim komunikasi, dan riset konsumen. Analisis produk juga dipakai di fintech dan e-commerce. Cek deskripsi tiap peran untuk tahu skill tambahan yang dibutuhkan.</p>
        """,
    ),
    (
        "mulai-belajar", "Mulai belajar",
        "Pilih satu jalur untuk dicoba. Mulai dengan spreadsheet dan akhiri dengan satu hasil yang bisa kamu jelaskan saat melamar magang.",
        """
        <ol class="mp-roadmap">
          <li>
            <strong>Minggu 1–2</strong>
            <div><h3>Pilih satu pertanyaan</h3><p>Untuk MI, pilih satu isu publik dan catat sumbernya. Untuk OTT, petakan langkah dari membuka aplikasi sampai memutar tayangan pertama.</p></div>
          </li>
          <li>
            <strong>Minggu 3–6</strong>
            <div><h3>Rapikan data dan temukan pola</h3><p>Pakai Sheets atau Excel untuk membuat kategori, menghitung jumlah, dan menyajikan satu grafik. Pelajari SQL dasar saat kamu perlu menggabungkan data.</p></div>
          </li>
          <li>
            <strong>Minggu 7–10</strong>
            <div><h3>Buat satu hasil kerja</h3><p>Tulis ringkasan isu untuk MI atau rencana perbaikan fitur untuk OTT. Cantumkan bukti, asumsi, dan apa yang masih perlu diperiksa.</p></div>
          </li>
          <li>
            <strong>Minggu 11–12</strong>
            <div><h3>Siapkan portofolio dan latihan interview</h3><p>Susun hasilmu dalam satu halaman. Ceritakan pertanyaannya, prosesmu, temuan utama, dan langkah berikutnya.</p></div>
          </li>
        </ol>
        <p class="mp-gloss">Gunakan data publik yang boleh dipakai atau data rekaan yang diberi label jelas. Cek ulang sumber dan temuan, termasuk saat memakai AI.</p>
        """,
    ),
    (
        "tentang-mosaic", "Kenali kegiatan Mosaic",
        "Mosaic adalah kolektif mahasiswa Produksi Media UI yang belajar Media Intelligence dan OTT & Product.",
        """
        <p>Materi TWTW merangkum kegiatan seperti belajar membaca metrik, membuat visualisasi di Tableau, memahami tren OTT, dan mengenal cara komputer mengolah bahasa. Materi itu juga mencatat kunjungan ke Vidio, Netflix, dan Tokopedia serta kegiatan pengabdian bersama Vidio.</p>
        <p>Kalau kamu sudah menentukan minat, buka materi Mosaic untuk melihat topik dan kegiatan yang bisa kamu pelajari lebih lanjut.</p>
        """,
    ),
)

LEGACY_LINKS = {
    "mi": "cara-kerja",
    "ott": "cara-kerja",
    "career": "pilihan-karier",
    "mobility": "pilihan-karier",
    "readiness": "mulai-belajar",
    "assessment": "mulai-belajar",
    "mosaic": "tentang-mosaic",
    "research": "sumber",
}


def guide_html():
    data = chapter_data()
    toc = "".join(
        f'<li><a href="#{slug}">{title}</a></li>' for slug, title, _, _ in CHAPTERS
    )
    chapters = "".join(
        f'<section class="mp-chapter" id="{slug}" aria-labelledby="{slug}-heading" tabindex="-1">'
        f'<span class="mp-chapter-number" aria-hidden="true">{index:02d}</span>'
        f'<h2 id="{slug}-heading">{title}</h2><p class="mp-intro">{intro}</p>'
        f'{body}{data.get(slug, "")}</section>'
        for index, (slug, title, intro, body) in enumerate(CHAPTERS, 1)
    )
    return f"""
<div class="mp-guide" lang="id" id="awal">
  <a class="mp-skip" href="#dua-jalur">Lompat ke isi panduan</a>
  <header class="mp-masthead">
    <a class="mp-wordmark" href="#awal" aria-label="MosaicPath, kembali ke atas">
      <span class="mp-mark" aria-hidden="true"></span>MosaicPath
    </a>
    <span>Mosaic × POLAR Lab</span>
  </header>
  <div class="mp-hero">
    <div class="mp-hero-inner">
      <p class="mp-kicker">Panduan karier Produksi Media UI</p>
      <h1>Karier di balik <em>media.</em></h1>
      <p class="mp-lead">Kenali Media Intelligence dan OTT &amp; Product, pahami pekerjaan sehari-harinya, lalu temukan langkah belajar yang bisa kamu mulai minggu ini.</p>
      <a class="mp-start" href="#daftar-isi">Lihat urutan baca <span aria-hidden="true">↓</span></a>
    </div>
  </div>

  <div class="mp-reading">
    <aside class="mp-outline" id="daftar-isi">
      <nav aria-label="Urutan baca">
        <h2>Urutan baca</h2>
        <ol>{toc}</ol>
      </nav>
    </aside>
    <div class="mp-chapters" aria-label="Isi panduan">
      {chapters}
      <section class="mp-resources" id="sumber" aria-labelledby="sumber-heading" tabindex="-1">
        <h2 id="sumber-heading">Materi dan sumber</h2>
        <ul>
          <li>{external("S46", "Materi TWTW Mosaic")} <span>· Akses Drive bisa dibatasi</span></li>
          <li>{external("S47", "Instagram @mosaic.ui")}</li>
          <li>{external("S22", "Panduan AMEC untuk pengukuran komunikasi")}</li>
          <li>{external("S40", "Cara kerja tim produk Netflix")}</li>
        </ul>
        <p>Riset diperbarui {UPDATED}.</p>
      </section>
    </div>
  </div>

  <footer class="mp-footer">
    <span>Mosaic × POLAR Lab</span>
    <a href="#awal">Kembali ke atas ↑</a>
  </footer>
</div>
"""


def render_guide(old_view):
    scroll_script = (ROOT / "ui" / "scroll.html").read_text(encoding="utf-8")
    st.html(guide_html() + scroll_script, unsafe_allow_javascript=True)
    anchor = LEGACY_LINKS.get(old_view)
    if anchor:
        st.html(
            f'<script>if (!location.hash) document.getElementById("{anchor}")?.scrollIntoView();</script>',
            unsafe_allow_javascript=True,
        )
