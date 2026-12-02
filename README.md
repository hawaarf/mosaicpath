# MosaicPath

Panduan satu halaman untuk mengenal Media Intelligence dan OTT & Product, dari Mosaic × POLAR Lab untuk Produksi Media UI. Urutan baca mencakup pengenalan, cara kerja, pilihan karier, langkah belajar, dan kegiatan Mosaic.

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

Sunting isi panduan di `ui/views.py`. Bahan dasar ada di `data/research.md` dan `data/sources.tsv`. Cocokkan perubahan isi dengan sumber dan jalankan tes untuk memeriksa tautan bagian panduan. Periksa tautan secara berkala, terutama folder Drive yang memerlukan akses.

Preferensi audio disimpan di browser.
