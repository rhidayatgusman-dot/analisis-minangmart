Markdown
# 🛒 Dari 5.231 Transaksi Mentah Menjadi Strategi Laba: Analisis Penjualan Minang Mart 2025

[![Python](https://img.shields.io/badge/Python-3.13-2563EB?logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Wrangling-150458?logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![SQLite](https://img.shields.io/badge/SQL-SQLite-003B57?logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Excel](https://img.shields.io/badge/Excel-BI%20Dashboard-1D6F42?logo=microsoft-excel&logoColor=white)](https://www.microsoft.com/excel)
[![Ethics](https://img.shields.io/badge/Data%20Privacy-UU%20PDP%20Ready-0F766E)](#etika-data--pelindungan-data-pribadi)

> **Bagaimana data ritel di Padang, Bukittinggi, dan Pariaman membantu menjawab satu pertanyaan krusial: *bagaimana cara meningkatkan laba Minang Mart di tahun 2026 tanpa terjebak ilusi angka kotor maupun diskon yang kurang tepat sasaran?***

Proyek ini merupakan portofolio akhir **Pelatihan Berbasis Kompetensi Junior Data Analis — BPVP Padang** yang disusun oleh **Rahmat Hidayat Gusman**. Seluruh proses dikerjakan secara *end-to-end*—mulai dari membersihkan data transaksi mentah, membangun kueri SQL, merancang dashboard interaktif di Excel, menggali cerita data (*data storytelling*), hingga melindungi privasi data pelanggan sebelum dipublikasikan.

---

## ⚡ Cuplikan Angka Utama (Executive Snapshot)
* **5.231 → 5.173 Transaksi:** Audit kualitas data menyaring duplikat, nilai kosong, format tanggal tidak seragam, dan *outlier* kuantitas sepanjang periode **2025-01-01 s.d. 2025-12-31**.
* **Rp332,80 Juta Pendapatan Bersih:** Mengoreksi distorsi pencatatan kotor sebesar **Rp498,53 juta** (selisih **Rp165,72 juta** akibat duplikat dan kesalahan input kuantitas seperti `qty = 999`).
* **Rp70,17 Juta Total Laba (Margin 21,1%):** Dihitung dari selisih pendapatan bersih terhadap modal produk (`total - qty * harga_modal`), dengan **964 transaksi besar** (`>= Rp100.000`).
* **Rabu Paling Sibuk (Rp989 rb/hari):** Hari dengan rata-rata pendapatan harian tertinggi di antara tiga cabang.
* **Korelasi Diskon vs Qty `-0,003`:** Potongan diskon belum terbukti menaikkan rata-rata jumlah item yang dibeli pelanggan.

---

## 🎯 Latar Belakang & Pertanyaan Bisnis
**Minang Mart** mengoperasikan tiga cabang ritel di **Padang**, **Bukittinggi**, dan **Pariaman**. Dalam operasional harian, data mentah sering kali menyimpan jebakan—mulai dari baris ganda, format tanggal campur, hingga angka kuantitas yang tidak realistis. Jika langsung dianalisis tanpa pembersihan, keputusan bisnis bisa meleset jauh.

Proyek ini dirancang untuk menjawab empat pertanyaan utama:
1. **Integritas Data:** Seberapa besar perubahan nilai penjualan sebelum dan sesudah data dibersihkan?
2. **Dinamika Cabang & Waktu:** Bagaimana kontribusi tiap kota dan hari apa yang mencatat rata-rata pendapatan harian tertinggi?
3. **Mesin Laba Sebenarnya:** Kategori produk mana yang unggul dari sisi omzet, laba nominal, maupun persentase margin—serta bagaimana dominasi metode pembayaran seperti **QRIS**?
4. **Efektivitas Diskon:** Apakah diskon 5% atau 10% mendorong pelanggan membeli lebih banyak unit (`qty`)?

---

## 🧰 Stack Teknologi & Peran Masing-Masing Alat
* **Python (`pandas`, `numpy`, `matplotlib`, `seaborn`):** Pembersihan data otomatis, penggabungan tabel (`merge`), kalkulasi vektor & flag transaksi besar (`np.where`), tabel pivot, matriks korelasi, dan grafik berorientasi temuan.
* **SQLite (`sqlite3`):** Penyimpanan tabel relasional (`transaksi`, `produk`, `toko`) serta penulisan kueri `SELECT`, `WHERE`, `JOIN`, `GROUP BY`, dan `HAVING` untuk agregasi lintas tabel.
* **Microsoft Excel:** Pengolahan tabel terstruktur (`tblData`), rumus KPI (`SUM`, `COUNTA`, `SUMIFS`, `COUNTIFS`, `XLOOKUP`), PivotTable, PivotChart, dan Slicer pada dashboard satu halaman.
* **Git & GitHub:** Pelacakan riwayat perubahan kode, pemisahan file lokal/sensitif lewat `.gitignore`, dan dokumentasi portofolio publik.

---

## 🗂️ Struktur Repositori
```text
analisis-minangmart/
├── data/
│   └── pelanggan_anonim.csv          # Data pelanggan yang sudah disamarkan & di-hash (aman dipublikasikan)
├── notebooks/
│   ├── pembersihan.py                # Skrip pemeriksaan & pembersihan awal
│   ├── p7_pembersihan_data.py        # Audit & pembersihan 5.231 baris transaksi mentah
│   ├── p9_analisis_data_python.py    # Merge tabel, hitung laba (NumPy), pivot bulan x toko, & top 5 produk
│   ├── p11_sql_analisis_data.py      # Kueri SQLite (JOIN, GROUP BY, HAVING) & grafik pendapatan per kota
│   ├── p12_spreadsheet_dashboard.py  # Penyiapan data & verifikasi KPI dashboard Excel
│   ├── p13_eda_storytelling.py       # EDA lanjutan, heatmap korelasi, & grafik cerita data
│   └── tugas_mandiri.py              # Skrip tugas mandiri & eksplorasi lanjutan
├── output/
│   ├── latihan_dashboard.xlsx        # Workbook dashboard BI Excel satu halaman
│   ├── slide1_hari_tersibuk.png      # Visualisasi Temuan 1: Rata-rata pendapatan harian
│   ├── slide2_laba_kategori.png      # Visualisasi Temuan 2: Laba & margin per kategori produk
│   └── slide3_pengaruh_diskon.png    # Visualisasi Temuan 3: Pengaruh diskon terhadap kuantitas beli
├── .gitignore                        # Mengecualikan database lokal (*.db), __pycache__, & file sementara
└── README.md                         # Dokumentasi lengkap proyek



🔍 Alur Kerja & Temuan Utama (Konteks → Temuan → Rekomendasi)
1. Pembersihan Data & Validasi Finansial (p7 & p9)
Pada data mentah (5.231 baris), ditemukan 30 baris duplikat, 18 nilai qty kosong, 10 nilai qty tidak wajar (<= 0 dan 999), 120 tanggal non-ISO (DD/MM/YYYY), serta variasi penulisan metode bayar (qris, tunai, debit). Setelah pembersihan dan standardisasi, tersisa 5.173 transaksi bersih dengan total pendapatan Rp332.803.050 (turun Rp165.724.975 dari total kotor Rp498.528.025) dan laba bersih Rp70.170.450 (margin 21,1%). Dari sisi wilayah dan kanal bayar (p11), Padang memimpin pendapatan (Rp159,9 jt), diikuti Bukittinggi (Rp106,3 jt) dan Pariaman (Rp66,6 jt), sementara QRIS menjadi metode bayar terbesar (2.355 transaksi / Rp150,4 jt).

2. Temuan 1 — Pola Hari Tersibuk (slide1_hari_tersibuk.png)
Temuan: Rata-rata pendapatan harian memuncak pada hari Rabu (Rp989 rb/hari), disusul Sabtu (Rp965 rb/hari) dan Jumat (Rp947 rb/hari), sedangkan Selasa dan Minggu berada di titik terendah (Rp833 rb/hari).

Rekomendasi: Sesuaikan jadwal shift kasir dan pastikan stok produk cepat laku sudah terisi penuh pada Selasa malam dan Jumat sore menjelang puncak transaksi Rabu dan Sabtu.

3. Temuan 2 — Profitabilitas Kategori Produk (slide2_laba_kategori.png)
Temuan: Kategori Sembako menyumbang pendapatan terbesar (Rp115,0 jt) namun memiliki margin paling tipis (14,0% / laba Rp16,1 jt). Sebaliknya, Makanan Olahan menghasilkan laba nominal terbesar (Rp24,5 jt; margin 24,9%), dan Minuman mencatat persentase margin laba tertinggi (27,1%; laba Rp14,4 jt).

Rekomendasi: Dorong promosi bundling serta penempatan cross-merchandising untuk kategori Minuman dan Makanan Olahan di area kasir atau bersama pembelian Sembako agar margin keseluruhan toko meningkat.

4. Temuan 3 — Evaluasi Program Diskon (slide3_pengaruh_diskon.png)
Temuan: Korelasi linear antara diskon_pct dan qty hanya -0,003 (mendekati nol). Rata-rata kuantitas pembelian nyaris tidak berubah: 2,36 unit pada transaksi tanpa diskon (4.498 transaksi), 2,36 unit pada diskon 5% (567 transaksi), dan 2,31 unit pada diskon 10% (108 transaksi).

Rekomendasi: Evaluasi pemberian diskon langsung yang tidak menaikkan volume item; alihkan anggaran promosi ke diskon bersyarat (minimum purchase) atau bundling produk bermargin tinggi.

🛡️ Etika Data & Pelindungan Data Pribadi
Sebagai bagian dari standar etika analisis data dan kepatuhan terhadap UU No. 27 Tahun 2022 tentang Pelindungan Data Pribadi:

Seluruh dataset bersifat sintetis untuk keperluan pelatihan dan portofolio.

Informasi kontak langsung seperti nomor telepon (no_hp) disamarkan (masking) dan dihapus sebelum publikasi.

id_pelanggan dipseudonimisasi menggunakan hash SHA-256 dengan salt rahasia terpisah (tidak ikut diunggah ke repositori), sehingga berkas data/pelanggan_anonim.csv hanya memuat kolom aman: kota, tahun_daftar, jenis_member, dan kode_pelanggan.

🧑‍💻 Penyusun
Rahmat Hidayat Gusman

Peserta Pelatihan Berbasis Kompetensi Junior Data Analis — BPVP Padang

Repositori: https://github.com/rhidayatgusman-dot/analisis-minangmart
