# Analisis Penjualan Minang Mart 2025

## Ringkasan
Proyek analisis data penjualan **Minang Mart** tahun 2025 mencakup 5.000+ transaksi (5.231 baris data mentah menjadi 5.173 baris transaksi bersih) di tiga cabang toko (**Padang**, **Bukittinggi**, dan **Pariaman**). Analisis mencakup pembersihan data, kueri SQLite, penyusunan dashboard KPI di Excel, eksplorasi lanjutan (*data storytelling*), serta anonimisasi data pelanggan[cite: 5, 31, 33, 48, 53, 58, 67].

## Alat & Teknologi
- **Python**: `pandas`, `numpy`, `matplotlib`, `seaborn`[cite: 5, 40, 58]
- **SQL**: SQLite (`sqlite3`)[cite: 5, 48]
- **Spreadsheet & BI**: Microsoft Excel (`tblData`, `SUM`, `COUNTA`, `SUMIFS`, `COUNTIFS`, `XLOOKUP`, PivotTable, PivotChart, Slicer)[cite: 5, 53, 54, 55, 56]
- **Version Control**: Git & GitHub[cite: 5, 45]

## Struktur Repositori
- `data/` — Dataset aman/anonim (`pelanggan_anonim.csv`)[cite: 5, 45, 68]
- `notebooks/` — Skrip analisis Python (pembersihan data, analisis pandas/NumPy, SQLite, dashboard, dan EDA/storytelling)[cite: 5, 40, 45, 48, 53, 58]
- `output/` — Grafik cerita data (`slide1_hari_tersibuk.png`, `slide2_laba_kategori.png`, `slide3_pengaruh_diskon.png`) dan aset dashboard[cite: 5, 45, 55, 60]
- `README.md` — Dokumentasi proyek dan catatan etika data[cite: 5, 69, 73]

## Temuan Utama
1. **Hari Tersibuk**: **Rabu** mencatat rata-rata pendapatan harian tertinggi (**Rp989 rb/hari**), sehingga penjadwalan kasir dan stok perlu diperhatikan pada puncak kunjungan[cite: 5, 59, 61].
2. **Kategori Paling Menguntungkan**: **Makanan Olahan** menyumbang laba nominal terbesar (**Rp24,5 jt**), sedangkan **Minuman** memiliki persentase margin laba tertinggi (**27,1%**)[cite: 5, 41, 59].
3. **Pengaruh Diskon**: Korelasi antara `diskon_pct` dan `qty` sebesar **-0,003** (hampir tidak ada hubungan linear), sehingga efektivitas program diskon perlu dievaluasi[cite: 5, 59, 61].

## Etika Data
Dataset bersifat sintetis untuk keperluan latihan dan portofolio[cite: 5, 7]. Data pribadi langsung seperti nomor HP disamarkan/dihapus, dan `id_pelanggan` dipseudonimisasi menggunakan *hash* (`pelanggan_anonim.csv`) tanpa membagikan *salt* rahasia maupun data pribadi mentah[cite: 5, 67, 68, 73].
