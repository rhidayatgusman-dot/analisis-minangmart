# Analisis Penjualan Minang Mart 2025

## Ringkasan
Proyek analisis data penjualan **Minang Mart** tahun 2025 mencakup 5.000+ transaksi di tiga toko (**Padang**, **Bukittinggi**, dan **Pariaman**). Analisis ini dilakukan untuk membersihkan data transaksi mentah, mengidentifikasi pola pendapatan harian, kategori produk dan metode pembayaran paling berkontribusi, pengaruh diskon terhadap kuantitas pembelian, serta menyusun ringkasan visual dan temuan bisnis.

## Alat & Teknologi
- **Python**: `pandas`, `numpy`, `matplotlib`, `seaborn`, `scikit-learn`
- **SQL**: SQLite (`sqlite3`)
- **Spreadsheet & BI**: Microsoft Excel (Tabel `tblData`, rumus `SUM`/`COUNTA`/`SUMIFS`/`COUNTIFS`, `XLOOKUP`, PivotTable, PivotChart, Slicer)
- **Version Control**: Git & GitHub

## Struktur Repositori
- `data/` — Dataset aman/anonim (`pelanggan_anonim.csv`)
- `notebooks/` — Skrip Python untuk pembersihan data, SQL, EDA, dan analisis
- `output/` — Grafik visualisasi hasil analisis (`slide1_hari_tersibuk.png`, `slide2_laba_kategori.png`, `slide3_pengaruh_diskon.png`)
- `README.md` — Dokumentasi proyek dan catatan etika data

## Temuan Utama
1. **Performa & Pendapatan**: Total pendapatan bersih tercatat **Rp332.803.050** dengan total laba **Rp70.170.450** (margin laba **21,1%**).
2. **Pola Hari & Kategori**: **Rabu** mencatat rata-rata pendapatan harian tertinggi (**Rp989 rb/hari**). Kategori **Makanan Olahan** menyumbang laba terbesar (**Rp24,5 jt**), sedangkan margin tertinggi berada pada **Minuman** (**27,1%**).
3. **Evaluasi Diskon**: Korelasi antara diskon dan kuantitas pembelian (`qty`) sebesar **-0,003** (hampir tidak ada hubungan linear), sehingga efektivitas program diskon perlu dievaluasi.

## Etika Data & Pelindungan Data Pribadi
- Dataset latihan bersifat sintetis untuk keperluan pembelajaran dan portofolio.
- Kolom pengenal langsung seperti nomor HP disamarkan/dihapus, dan `id_pelanggan` dipseudonimisasi menggunakan *hash* (tanpa mempublikasikan data pribadi mentah).
