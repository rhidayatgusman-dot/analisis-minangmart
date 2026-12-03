# Analisis Penjualan Minang Mart 2025

## Ringkasan
Proyek analisis data penjualan **Minang Mart** tahun 2025 mencakup 5.000+ baris transaksi di tiga toko (**Padang**, **Bukittinggi**, dan **Pariaman**). Analisis ini dilakukan untuk membersihkan data transaksi mentah, mengidentifikasi pola pendapatan per hari, kategori produk dan metode pembayaran paling berkontribusi, pengaruh diskon terhadap kuantitas pembelian, serta menyusun ringkasan visual dan temuan bisnis.

## Alat & Teknologi
- **Python**: `pandas`, `numpy`, `matplotlib`, `seaborn`, `scikit-learn`
- **SQL**: SQLite (`sqlite3`)
- **Spreadsheet & BI**: Microsoft Excel (Tabel `tblData`, rumus `SUM`/`COUNTA`/`SUMIFS`/`COUNTIFS`, PivotTable, PivotChart, Slicer)
- **Version Control**: Git & GitHub

## Struktur Repositori
- `data/` — Dataset aman/anonim untuk keperluan portofolio (`pelanggan_anonim.csv`)
- `notebooks/` — Skrip Python untuk pembersihan data, EDA, analisis, dan pemodelan
- `output/` — Grafik visualisasi dan aset hasil analisis
- `README.md` — Dokumentasi proyek dan catatan etika data

## Temuan Utama
1. **Pola Pendapatan & Performa Wilayah**: Total penjualan bersih tahun 2025 sebesar **Rp332.803.050** dari **5.173 transaksi** (setelah pembersihan data duplikat, nilai `qty` kosong/tidak wajar, serta penyeragaman format tanggal dan metode bayar), dengan **Padang** mencatat pendapatan tertinggi (**Rp159,9 juta**), diikuti **Bukittinggi** (**Rp106,3 juta**) dan **Pariaman** (**Rp66,6 juta**).
2. **Kategori & Metode Pembayaran**: **Sembako** menyumbang pendapatan terbesar (**Rp115,0 juta**), sementara **Minuman** memiliki margin laba tertinggi (**27,1%**); pada metode pembayaran, **QRIS** unggul di Padang dan Bukittinggi, sedangkan **Tunai** memimpin di Pariaman.
3. **Evaluasi Diskon**: Korelasi antara persentase diskon (`diskon_pct`) dan jumlah pembelian (`qty`) sangat lemah/mendekati nol (`-0,003`), sehingga program diskon perlu dievaluasi agar lebih tepat sasaran terhadap peningkatan volume dan laba.

## Etika Data & Pelindungan Data Pribadi
- Dataset yang digunakan dalam latihan bersifat sintetis untuk tujuan pembelajaran dan portofolio.
- Kolom pengenal langsung seperti nomor HP dihapus/disamarkan, dan `id_pelanggan` dipseudonimisasi menggunakan *hash* SHA-256 dengan *salt* (tanpa mempublikasikan *salt* maupun data pribadi mentah).
