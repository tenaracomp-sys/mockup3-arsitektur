# MOCK 3 — Website Sekolah Arsitektur UII

Berkas tunggal HTML untuk pratinjau desain website Sekolah Arsitektur, Universitas Islam Indonesia.
Tidak butuh server, tidak butuh internet, tidak ada dependensi luar.

Status: **mock untuk pratinjau dan pembahasan internal**, belum untuk tayang. Ada 23 tanda
verifikasi di dalamnya yang harus selesai sebelum dipublikasikan (lihat bagian Tanda Verifikasi).

## Cara membuka

1. Ekstrak zip.
2. Klik dua kali `MOCK_3.html`. Semua halaman, gambar, dan gaya sudah ada di dalam berkas itu.

Navigasi memakai hash, misalnya `MOCK_3.html#riset`. Halaman yang tersedia:

`beranda` `program` `sarjana` `iup` `ppar` `magister` `akreditasi` `akademik` `riset`
`penerimaan` `tentang` `fakta` `dosen` `faq` `commons`

## Cara membangun ulang

Butuh Python 3.9 atau lebih baru, tanpa paket tambahan.

```
python build_mock2.py
```

Keluaran dua berkas: `MOCK_3.html` dan `llms.txt`. Hasil build bersifat reprodusibel. Build dari
sumber yang sama selalu menghasilkan MD5 yang sama.

MD5 acuan: `a3803d3ff5a58d456fd6c84943dede4a` (939590 byte, 15 halaman).

## Isi paket

- `MOCK_3.html` — hasil build, satu berkas mandiri.
- `build_mock2.py` — sumber tunggal. Semua teks, CSS, dan JavaScript ada di sini. Jangan mengedit
  `MOCK_3.html` langsung karena akan tertimpa saat build berikutnya.
- `dosen.json` — 37 record dosen (36 dosen aktif dan 1 dosen emeritus) dengan bidang keahlian,
  research area, dan tautan SINTA.
- `llms.txt` — ringkasan situs untuk mesin pencari dan asisten AI.
- `uii_img/` — 5 foto dan logo yang tertanam sebagai data URI saat build.
- `BACA_DULU_MOCK3.txt` — catatan kerja penulis konten. Bukan bagian dari situs.

## Arsitektur teknis

- HTML, CSS, dan JavaScript vanilla. Tanpa framework, tanpa CDN, tanpa build tool.
- Navigasi satu halaman dengan hash. Hanya satu `<main class="page">` yang aktif, sisanya `display:none`.
- Data dosen disuntik ke peramban saat build (`MATCHDATA`), lalu pencocokan topik dijalankan di
  peramban. Tidak ada permintaan jaringan, tidak ada data yang dikirim ke mana pun.
- Gambar tertanam sebagai `data:image/...` sehingga berkas tunggal bisa dipindah tanpa kehilangan aset.
- Animasi masuk memakai IntersectionObserver dan dimatikan otomatis bila pengguna memilih
  `prefers-reduced-motion`. Ada aturan `@media print` supaya semua bagian tercetak.
- Metadata mesin pencari: JSON-LD (`CollegeOrUniversity`, `FAQPage`, `ItemList` area riset,
  `ItemList` 37 dosen) dan `llms.txt`.

## Cara menayangkan

Sebagai berkas tunggal, `MOCK_3.html` bisa diunggah apa adanya ke hosting statis mana pun
(GitHub Pages, Netlify, cPanel, nginx). Untuk uji lokal:

```
python -m http.server 8080
```

lalu buka `http://127.0.0.1:8080/MOCK_3.html`.

Bila nanti dipasang di domain asli, ganti `https://architecture.uii.ac.id/` pada JSON-LD
di `build_mock2.py` agar cocok dengan alamat final.

## Tanda verifikasi

23 tanda di 7 halaman. Semuanya tampil sebagai label kecil berlatar terang. Sebelum tayang,
isi datanya lalu hapus `span class="cek"` di `build_mock2.py`.

- akreditasi (3) nomor SK Profesi, sertifikat KAAB, izin Program Doktor
- fakta (2) gelar M.Ars., durasi Program Profesi
- dosen (1) jumlah dosen 36 / 4 guru besar / 17 doktor, verifikasi per semester
- ppar (1) jumlah 23 arsitek lulus 2026
- commons (8) nama proyek, lokasi, tahun, pihak yang dibantu, status peluncuran AoC
- faq (5) sertifikat, ketentuan jalur cepat, status AoC, izin Doktor, biaya Magister
- tentang (2) angka dosen, satu label umum

Catatan: label ini sengaja terlihat supaya tim tahu mana yang belum beres. Jangan diganti menjadi
catatan internal berisi proses kerja, karena halaman ini dibaca publik.

## Sudah diuji

- 15 halaman tanpa luapan horizontal pada lebar 320, 360, 390, 768, 1024, dan 1440 piksel.
- Tidak ada galat JavaScript di konsol pada 15 halaman.
- Tidak ada gambar gagal muat. Tidak ada id ganda. Tidak ada tautan jangkar yang menunjuk ke
  bagian yang tidak ada.
- JSON-LD sah dan bisa diurai, tanpa label kerja di dalamnya.
- Pencocokan topik riset berjalan, misalnya kata kunci `bambu` mengembalikan dosen yang tepat.
- Build reprodusibel, MD5 stabil.

## Yang belum ada

- Rilis model untuk foto berisi orang (foto terpilih saat ini tanpa orang).
- Daftar proyek Architecture of Commons yang sudah diverifikasi.
- Nomor SK, sertifikat, dan izin yang disebut di daftar tanda verifikasi.
- Halaman detail dosen per orang (sekarang masih satu direktori dengan tautan SINTA).
