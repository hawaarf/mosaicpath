# MosaicPath

Panduan eksplorasi karier Media Intelligence dan OTT & Product untuk Produksi Media UI 25/26, dari Mosaic × POLAR Lab. Konten riset bertanggal 2 Desember 2026.

## Jalankan secara lokal

Gunakan Python 3.12 dari direktori ini.

```sh
python -m pip install -r requirements.txt
streamlit run app.py
python -m unittest discover -s tests
```

## Streamlit Community Cloud

Pilih repositori `hawaarf/mosaicpath`, branch `main`, dan entrypoint `app.py`. Gunakan Python 3.12. Aplikasi membaca berkas lokal dan tidak memerlukan secrets atau layanan data tambahan.

## Musik

`static/mosaic-theme.mp3` berisi track yang disediakan pemilik. Ganti dengan MP3 yang diizinkan untuk distribusi publik jika diperlukan. Aplikasi mencoba memutar dengan volume 28% dan loop. Jika autoplay bersuara diblokir, interaksi pengguna dapat memulai track. Kontrol pemutar dapat menjeda, mute, atau mengubah volume. Preferensi dan posisi dipulihkan saat penyimpanan lokal browser tersedia. Situs tetap berjalan apabila berkas dihapus.

## Pemeliharaan riset

Perbarui `data/research.md`, `data/metrics.json`, dan `data/sources.tsv` berdasarkan sumber yang dapat ditelusuri. Jaga kesesuaian ID sumber, definisi metrik, periode, wilayah, dan status data. Jalankan `python catalog.py` setelah penyuntingan tabel peran, kasus atau transisi, lalu jalankan tes. Posting pekerjaan adalah contoh historis. Periksa tautan secara berkala, terutama posting dan folder Drive yang memerlukan akses.

Pilihan refleksi dan checklist hanya berlaku di sesi aplikasi. Preferensi audio disimpan di browser.
