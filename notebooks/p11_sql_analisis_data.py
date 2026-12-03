# [ALUR LOGIKA FILE]: Jobsheet 11: SQL untuk Analisis Data - Gabungan Semua Langkah

import sqlite3  # [Alur: Muat library/modul yang dibutuhkan] import = muat library/modul | sqlite3 = modul database SQLite bawaan Python
from pathlib import Path  # [Alur: Muat library/modul yang dibutuhkan] from = ambil dari modul/paket | pathlib = pengenal/atribut 'pathlib' | import = muat library/modul | Path = kelas pengelola path file/folder dari pathlib
import pandas as pd  # [Alur: Muat library/modul yang dibutuhkan] import = muat library/modul | pandas = pengenal/atribut 'pandas' | as = beri nama alias/singkatan | pd = alias pandas
import matplotlib.pyplot as plt  # [Alur: Muat library/modul yang dibutuhkan] import = muat library/modul | matplotlib = pengenal/atribut 'matplotlib' | pyplot = pengenal/atribut 'pyplot' | as = beri nama alias/singkatan | plt = alias matplotlib.pyplot

def cari_data(nama_file):  # [Alur: Siapkan pencari lokasi dataset] def = buat fungsi | cari_data = nama fungsi | nama_file = parameter nama file CSV/XLSX
    for folder in [  # [Alur: Telusuri kandidat folder] for = ulangi | folder = tiap lokasi | in [ = daftar folder pencarian
        Path("."),  # [Alur: Cek folder kerja aktif] Path('.') = direktori kerja terminal saat ini
        Path(__file__).parent,  # [Alur: Cek folder skrip] __file__ = lokasi skrip ini | .parent = folder tempat skrip berada
        Path(__file__).resolve().parents[1] / "Jobsheet7",  # [Alur: Cek hasil pembersihan di Jobsheet7] parents[1] = folder Latihan2 | / 'Jobsheet7' = ambil transaksi_bersih.csv
        Path("data_praktik"),  # [Alur: Cek subfolder data_praktik] Path('data_praktik') = folder data_praktik di direktori aktif
        Path(__file__).resolve().parents[1] / "data_praktik",  # [Alur: Cek data_praktik di induk 1] resolve().parents[1] = naik 1 folder ke Latihan2 lalu masuk data_praktik
        Path(__file__).resolve().parents[2] / "data_praktik",  # [Alur: Cek data_praktik di induk 2] resolve().parents[2] = naik 2 folder ke folder proyek utama lalu masuk data_praktik
    ]:  # [Alur: Tutup list dan mulai blok] akhiri list lalu ':' memulai badan perulangan/fungsi
        calon = folder / nama_file  # [Alur: Bentuk path kandidat file] calon = variabel path | folder / nama_file = gabungkan path folder dan nama file
        if calon.exists():  # [Alur: Cek keberadaan file] if = jika | calon.exists() = file benar-benar ada di disk
            return calon  # [Alur: Kembalikan path yang ditemukan] return = kembalikan nilai | calon = path file yang valid
    return Path(nama_file)  # [Alur: Fallback jika belum ketemu] return = kembalikan | Path(nama_file) = path standar agar pesan error tetap jelas

# LANGKAH 1: BUAT DATABASE DARI CSV
db_path = Path(__file__).with_name("minangmart.db")  # [Alur: Simpan/proses hasil ke variabel db_path] db_path = path file database minangmart.db | = (isi/simpan nilai ke variabel) | Path = kelas pengelola path file/folder dari pathlib | __file__ = lokasi file skrip Python ini | with_name() = ganti nama file pada path di folder yang sama | "minangmart.db" = teks/format
con = sqlite3.connect(db_path)  # [Alur: Simpan/proses hasil ke variabel con] con = objek koneksi database SQLite | = (isi/simpan nilai ke variabel) | sqlite3 = modul database SQLite bawaan Python | connect() = buka koneksi ke database SQLite | db_path = path file database minangmart.db
pd.read_csv(cari_data("transaksi_bersih.csv")).to_sql("transaksi", con, if_exists="replace", index=False)  # [Alur: Baca file dataset ke dalam DataFrame] pd = alias pandas | read_csv() = baca file CSV menjadi DataFrame | cari_data = pengenal/atribut 'cari_data' | "transaksi_bersih.csv" = teks/format | to_sql() = simpan DataFrame ke tabel database SQL | "transaksi" = teks/format | con = objek koneksi database SQLite | if_exists = tindakan jika tabel SQL sudah ada ('replace' = timpa) | = (isi/simpan nilai ke variabel) | "replace" = teks/format | index = pengaturan penyertaan indeks saat simpan/tampil | False = nilai logika salah
pd.read_csv(cari_data("produk.csv")).to_sql("produk", con, if_exists="replace", index=False)  # [Alur: Baca file dataset ke dalam DataFrame] pd = alias pandas | read_csv() = baca file CSV menjadi DataFrame | cari_data = pengenal/atribut 'cari_data' | "produk.csv" = teks/format | to_sql() = simpan DataFrame ke tabel database SQL | "produk" = teks/format | con = objek koneksi database SQLite | if_exists = tindakan jika tabel SQL sudah ada ('replace' = timpa) | = (isi/simpan nilai ke variabel) | "replace" = teks/format | index = pengaturan penyertaan indeks saat simpan/tampil | False = nilai logika salah
pd.read_csv(cari_data("toko.csv")).to_sql("toko", con, if_exists="replace", index=False)  # [Alur: Baca file dataset ke dalam DataFrame] pd = alias pandas | read_csv() = baca file CSV menjadi DataFrame | cari_data = pengenal/atribut 'cari_data' | "toko.csv" = teks/format | to_sql() = simpan DataFrame ke tabel database SQL | "toko" = teks/format | con = objek koneksi database SQLite | if_exists = tindakan jika tabel SQL sudah ada ('replace' = timpa) | = (isi/simpan nilai ke variabel) | "replace" = teks/format | index = pengaturan penyertaan indeks saat simpan/tampil | False = nilai logika salah

def q(sql):  # [Alur: Definisikan fungsi q()] def = definisikan fungsi baru | q = fungsi pembantu untuk menjalankan query SQL | sql = pengenal/atribut 'sql'
    return pd.read_sql(sql, con)  # [Alur: Kembalikan nilai hasil fungsi] return = kembalikan hasil fungsi | pd = alias pandas | read_sql() = jalankan query SQL dan ambil hasil sebagai DataFrame | sql = pengenal/atribut 'sql' | con = objek koneksi database SQLite

print(q("SELECT name FROM sqlite_master WHERE type='table'"))  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | q = fungsi pembantu untuk menjalankan query SQL

# LANGKAH 2: SELECT DAN LIMIT
print(q((  # [Alur: Mulai jalankan dan cetak query SQL] print() = tampilkan hasil | q() = eksekusi query SQL ke pandas
    "SELECT id_transaksi, tanggal, id_produk, qty, total\n"  # [Alur: Susun query SQL] SELECT = pilih kolom yang ingin ditampilkan
    "FROM transaksi\n"  # [Alur: Susun query SQL] FROM = tentukan tabel sumber data
    "LIMIT 5\n"  # [Alur: Susun query SQL] LIMIT = batasi jumlah baris hasil yang diambil
)))  # [Alur: Tutup teks query, q(), dan print()] tutup kurung string SQL, fungsi q(), dan fungsi print()

# LANGKAH 3: WHERE DAN ORDER BY
print(q((  # [Alur: Mulai jalankan dan cetak query SQL] print() = tampilkan hasil | q() = eksekusi query SQL ke pandas
    "SELECT id_transaksi, tanggal, metode_bayar, total\n"  # [Alur: Susun query SQL] SELECT = pilih kolom yang ingin ditampilkan
    "FROM transaksi\n"  # [Alur: Susun query SQL] FROM = tentukan tabel sumber data
    "WHERE metode_bayar = 'QRIS'\n"  # [Alur: Susun query SQL] WHERE = saring baris berdasarkan syarat sebelum dikelompokkan
    "ORDER BY total DESC\n"  # [Alur: Susun query SQL] ORDER BY = urutkan hasil query (ASC naik / DESC turun) | DESC = urutkan dari terbesar ke terkecil
    "LIMIT 5\n"  # [Alur: Susun query SQL] LIMIT = batasi jumlah baris hasil yang diambil
)))  # [Alur: Tutup teks query, q(), dan print()] tutup kurung string SQL, fungsi q(), dan fungsi print()

# LANGKAH 4: GROUP BY
print(q((  # [Alur: Mulai jalankan dan cetak query SQL] print() = tampilkan hasil | q() = eksekusi query SQL ke pandas
    "SELECT metode_bayar,\n"  # [Alur: Susun query SQL] SELECT = pilih kolom yang ingin ditampilkan
    "       COUNT(*) AS jumlah,\n"  # [Alur: Susun query SQL] COUNT(*) = hitung jumlah baris | AS = beri nama alias kolom
    "       ROUND(SUM(total)) AS pendapatan\n"  # [Alur: Susun query SQL] SUM() = jumlahkan nilai kolom | ROUND() = bulatkan angka hasil | AS = beri nama alias kolom/tabel
    "FROM transaksi\n"  # [Alur: Susun query SQL] FROM = tentukan tabel sumber data
    "GROUP BY metode_bayar\n"  # [Alur: Susun query SQL] GROUP BY = kelompokkan baris berdasarkan nilai kolom untuk agregasi
    "ORDER BY pendapatan DESC\n"  # [Alur: Susun query SQL] ORDER BY = urutkan hasil query (ASC naik / DESC turun) | DESC = urutkan dari terbesar ke terkecil
)))  # [Alur: Tutup teks query, q(), dan print()] tutup kurung string SQL, fungsi q(), dan fungsi print()

# LANGKAH 5: JOIN DAN HAVING
print(q((  # [Alur: Mulai jalankan dan cetak query SQL] print() = tampilkan hasil | q() = eksekusi query SQL ke pandas
    "SELECT p.kategori,\n"  # [Alur: Susun query SQL] SELECT = pilih kolom yang ingin ditampilkan
    "       COUNT(*) AS transaksi,\n"  # [Alur: Susun query SQL] COUNT(*) = hitung jumlah baris | AS = beri nama alias kolom
    "       ROUND(SUM(t.total) / 1e6, 1) AS pendapatan_juta\n"  # [Alur: Susun query SQL] SUM() = jumlahkan nilai kolom | ROUND() = bulatkan angka hasil | AS = beri nama alias kolom/tabel
    "FROM transaksi t\n"  # [Alur: Susun query SQL] FROM = tentukan tabel sumber data
    "JOIN produk p ON t.id_produk = p.id_produk\n"  # [Alur: Susun query SQL] JOIN = gabungkan tabel lain berdasarkan kolom kunci yang cocok | ON = syarat pencocokan kolom kunci antar tabel
    "GROUP BY p.kategori\n"  # [Alur: Susun query SQL] GROUP BY = kelompokkan baris berdasarkan nilai kolom untuk agregasi
    "HAVING SUM(t.total) > 40000000\n"  # [Alur: Susun query SQL] HAVING = saring hasil kelompok setelah agregasi | SUM() = jumlahkan nilai kolom
    "ORDER BY pendapatan_juta DESC\n"  # [Alur: Susun query SQL] ORDER BY = urutkan hasil query (ASC naik / DESC turun) | DESC = urutkan dari terbesar ke terkecil
)))  # [Alur: Tutup teks query, q(), dan print()] tutup kurung string SQL, fungsi q(), dan fungsi print()

# LANGKAH 6: ANALISIS PER BULAN DAN TOKO
print(q((  # [Alur: Mulai jalankan dan cetak query SQL] print() = tampilkan hasil | q() = eksekusi query SQL ke pandas
    "SELECT substr(t.tanggal, 1, 7) AS bulan,\n"  # [Alur: Susun query SQL] SELECT = pilih kolom yang ingin ditampilkan | substr(teks, 1, 7) = potong 7 karakter pertama (YYYY-MM) | AS = beri nama alias kolom/tabel
    "       ROUND(SUM(t.total) / 1e6, 1) AS pendapatan_juta\n"  # [Alur: Susun query SQL] SUM() = jumlahkan nilai kolom | ROUND() = bulatkan angka hasil | AS = beri nama alias kolom/tabel
    "FROM transaksi t\n"  # [Alur: Susun query SQL] FROM = tentukan tabel sumber data
    "JOIN toko k ON t.id_toko = k.id_toko\n"  # [Alur: Susun query SQL] JOIN = gabungkan tabel lain berdasarkan kolom kunci yang cocok | ON = syarat pencocokan kolom kunci antar tabel
    "WHERE k.kota = 'Padang'\n"  # [Alur: Susun query SQL] WHERE = saring baris berdasarkan syarat sebelum dikelompokkan
    "GROUP BY bulan\n"  # [Alur: Susun query SQL] GROUP BY = kelompokkan baris berdasarkan nilai kolom untuk agregasi
    "ORDER BY bulan\n"  # [Alur: Susun query SQL] ORDER BY = urutkan hasil query (ASC naik / DESC turun)
)))  # [Alur: Tutup teks query, q(), dan print()] tutup kurung string SQL, fungsi q(), dan fungsi print()

# LANGKAH 7: QUERY KE DATAFRAME DAN GRAFIK
hasil = q((  # [Alur: Simpan hasil query SQL] hasil = variabel DataFrame | = (simpan) | q() = eksekusi query SQL
    "SELECT k.kota, ROUND(SUM(t.total) / 1e6, 1) AS pendapatan_juta\n"  # [Alur: Susun query SQL] SELECT = pilih kolom yang ingin ditampilkan | SUM() = jumlahkan nilai kolom | ROUND() = bulatkan angka hasil | AS = beri nama alias kolom/tabel
    "FROM transaksi t JOIN toko k ON t.id_toko = k.id_toko\n"  # [Alur: Susun query SQL] FROM = tentukan tabel sumber data | JOIN = gabungkan tabel lain berdasarkan kolom kunci yang cocok | ON = syarat pencocokan kolom kunci antar tabel
    "GROUP BY k.kota ORDER BY pendapatan_juta DESC\n"  # [Alur: Susun query SQL] GROUP BY = kelompokkan baris berdasarkan nilai kolom untuk agregasi | ORDER BY = urutkan hasil query (ASC naik / DESC turun) | DESC = urutkan dari terbesar ke terkecil
))  # [Alur: Tutup teks query dan q()] tutup kurung string SQL dan panggilan fungsi q()
print(hasil)  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | hasil = variabel penampung hasil olahan/query
plt.figure(figsize=(6.5, 3.2))  # [Alur: Buat kanvas grafik baru] plt = alias matplotlib.pyplot | figure() = buat kanvas grafik baru | figsize = ukuran gambar (lebar, tinggi) dalam inci | = (isi/simpan nilai ke variabel) | 6.5 = angka 6.5 | 3.2 = angka 3.2
plt.bar(hasil["kota"], hasil["pendapatan_juta"], color="#1F4E79")  # [Alur: Gambar visualisasi grafik dari data] plt = alias matplotlib.pyplot | bar() = gambar grafik batang vertikal | hasil = variabel penampung hasil olahan/query | "kota" = teks/format | "pendapatan_juta" = teks/format | color = kode warna grafik | = (isi/simpan nilai ke variabel) | "#1F4E79" = teks/format
plt.title("Pendapatan 2025 per kota toko (juta Rp)")  # [Alur: Atur label, judul, atau tata letak grafik] plt = alias matplotlib.pyplot | title() = beri judul grafik
plt.tight_layout()  # [Alur: Atur label, judul, atau tata letak grafik] plt = alias matplotlib.pyplot | tight_layout() = rapikan jarak elemen grafik otomatis
plt.show()  # [Alur: Tampilkan, simpan, atau tutup grafik] plt = alias matplotlib.pyplot | show() = tampilkan jendela grafik


# TUGAS MANDIRI: 3 PRODUK TERLARIS PER KOTA TOKO
query = (  # [Alur: Mulai susun teks multi-baris] query = gabungkan baris-baris string di dalam kurung ()
    "WITH penjualan_kota AS (\n"  # [Alur: Susun query SQL] WITH = buat tabel sementara (CTE) agar query bertingkat mudah dibaca | AS = beri nama alias kolom/tabel
    "    SELECT k.kota,\n"  # [Alur: Susun query SQL] SELECT = pilih kolom yang ingin ditampilkan
    "           p.nama_produk,\n"  # [Alur: Literal teks] string teks '           p.nama_produk,'
    "           SUM(t.qty) AS total_qty\n"  # [Alur: Susun query SQL] SUM() = jumlahkan nilai kolom | AS = beri nama alias kolom/tabel
    "    FROM transaksi t\n"  # [Alur: Susun query SQL] FROM = tentukan tabel sumber data
    "    JOIN produk p ON t.id_produk = p.id_produk\n"  # [Alur: Susun query SQL] JOIN = gabungkan tabel lain berdasarkan kolom kunci yang cocok | ON = syarat pencocokan kolom kunci antar tabel
    "    JOIN toko k ON t.id_toko = k.id_toko\n"  # [Alur: Susun query SQL] JOIN = gabungkan tabel lain berdasarkan kolom kunci yang cocok | ON = syarat pencocokan kolom kunci antar tabel
    "    GROUP BY k.kota, p.nama_produk\n"  # [Alur: Susun query SQL] GROUP BY = kelompokkan baris berdasarkan nilai kolom untuk agregasi
    "),\n"  # [Alur: Literal teks] string teks '),'
    "peringkat AS (\n"  # [Alur: Literal teks] string teks 'peringkat AS ('
    "    SELECT kota,\n"  # [Alur: Susun query SQL] SELECT = pilih kolom yang ingin ditampilkan
    "           nama_produk,\n"  # [Alur: Literal teks] string teks '           nama_produk,'
    "           total_qty,\n"  # [Alur: Literal teks] string teks '           total_qty,'
    "           ROW_NUMBER() OVER (PARTITION BY kota ORDER BY total_qty DESC) AS urutan\n"  # [Alur: Susun query SQL] ORDER BY = urutkan hasil query (ASC naik / DESC turun) | ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...) = beri nomor urut per kelompok | AS = beri nama alias kolom/tabel | ON = syarat pencocokan kolom kunci antar tabel | DESC = urutkan dari terbesar ke terkecil
    "    FROM penjualan_kota\n"  # [Alur: Susun query SQL] FROM = tentukan tabel sumber data
    ")\n"  # [Alur: Literal teks] string teks ')'
    "SELECT kota, urutan, nama_produk, total_qty\n"  # [Alur: Susun query SQL] SELECT = pilih kolom yang ingin ditampilkan
    "FROM peringkat\n"  # [Alur: Susun query SQL] FROM = tentukan tabel sumber data
    "WHERE urutan <= 3\n"  # [Alur: Susun query SQL] WHERE = saring baris berdasarkan syarat sebelum dikelompokkan
    "ORDER BY kota, urutan\n"  # [Alur: Susun query SQL] ORDER BY = urutkan hasil query (ASC naik / DESC turun)
)  # [Alur: Tutup kurung ekspresi/fungsi] menandai akhir blok argumen atau pengelompokan
print(pd.read_sql(query, con))  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | pd = alias pandas | read_sql() = jalankan query SQL dan ambil hasil sebagai DataFrame | query = teks perintah SQL | con = objek koneksi database SQLite
con.close()  # [Alur: Eksekusi perintah] con = objek koneksi database SQLite | close() = tutup koneksi/grafik
