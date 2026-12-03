# [ALUR LOGIKA FILE]: [ALUR LOGIKA FILE]: [ALUR LOGIKA FILE]: [ALUR LOGIKA FILE]: Jobsheet 11 - Tugas Mandiri | Menampilkan 3 produk terlaris (berdasarkan qty) di setiap kota toko

import sqlite3  # [Alur: Muat library/modul yang dibutuhkan] import = muat library/modul | sqlite3 = modul database SQLite bawaan Python
from pathlib import Path  # [Alur: Muat library/modul yang dibutuhkan] from = ambil dari modul/paket | pathlib = pengenal/atribut 'pathlib' | import = muat library/modul | Path = kelas pengelola path file/folder dari pathlib
import pandas as pd  # [Alur: Muat library/modul yang dibutuhkan] import = muat library/modul | pandas = pengenal/atribut 'pandas' | as = beri nama alias/singkatan | pd = alias pandas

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

db_path = Path(__file__).with_name("minangmart.db")  # [Alur: Simpan/proses hasil ke variabel db_path] db_path = path file database minangmart.db | = (isi/simpan nilai ke variabel) | Path = kelas pengelola path file/folder dari pathlib | __file__ = lokasi file skrip Python ini | with_name() = ganti nama file pada path di folder yang sama | "minangmart.db" = teks/format
con = sqlite3.connect(db_path)  # [Alur: Simpan/proses hasil ke variabel con] con = objek koneksi database SQLite | = (isi/simpan nilai ke variabel) | sqlite3 = modul database SQLite bawaan Python | connect() = buka koneksi ke database SQLite | db_path = path file database minangmart.db

if pd.read_sql("SELECT name FROM sqlite_master WHERE type='table' AND name IN ('transaksi','produk','toko')", con).shape[0] < 3:  # [Alur: Periksa kondisi percabangan if] if = percabangan jika kondisi benar | pd = alias pandas | read_sql() = jalankan query SQL dan ambil hasil sebagai DataFrame | con = objek koneksi database SQLite | shape = pengenal/atribut 'shape' | 0 = angka 0 | < (lebih kecil dari) | 3 = angka 3
    pd.read_csv(cari_data("transaksi_bersih.csv")).to_sql("transaksi", con, if_exists="replace", index=False)  # [Alur: Baca file dataset ke dalam DataFrame] pd = alias pandas | read_csv() = baca file CSV menjadi DataFrame | cari_data = pengenal/atribut 'cari_data' | "transaksi_bersih.csv" = teks/format | to_sql() = simpan DataFrame ke tabel database SQL | "transaksi" = teks/format | con = objek koneksi database SQLite | if_exists = tindakan jika tabel SQL sudah ada ('replace' = timpa) | = (isi/simpan nilai ke variabel) | "replace" = teks/format | index = pengaturan penyertaan indeks saat simpan/tampil | False = nilai logika salah
    pd.read_csv(cari_data("produk.csv")).to_sql("produk", con, if_exists="replace", index=False)  # [Alur: Baca file dataset ke dalam DataFrame] pd = alias pandas | read_csv() = baca file CSV menjadi DataFrame | cari_data = pengenal/atribut 'cari_data' | "produk.csv" = teks/format | to_sql() = simpan DataFrame ke tabel database SQL | "produk" = teks/format | con = objek koneksi database SQLite | if_exists = tindakan jika tabel SQL sudah ada ('replace' = timpa) | = (isi/simpan nilai ke variabel) | "replace" = teks/format | index = pengaturan penyertaan indeks saat simpan/tampil | False = nilai logika salah
    pd.read_csv(cari_data("toko.csv")).to_sql("toko", con, if_exists="replace", index=False)  # [Alur: Baca file dataset ke dalam DataFrame] pd = alias pandas | read_csv() = baca file CSV menjadi DataFrame | cari_data = pengenal/atribut 'cari_data' | "toko.csv" = teks/format | to_sql() = simpan DataFrame ke tabel database SQL | "toko" = teks/format | con = objek koneksi database SQLite | if_exists = tindakan jika tabel SQL sudah ada ('replace' = timpa) | = (isi/simpan nilai ke variabel) | "replace" = teks/format | index = pengaturan penyertaan indeks saat simpan/tampil | False = nilai logika salah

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
