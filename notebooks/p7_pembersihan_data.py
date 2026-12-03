# [ALUR LOGIKA FILE]: Jobsheet 7: Teknik Pengumpulan dan Pembersihan Data - Gabungan Semua Langkah

from pathlib import Path  # [Alur: Muat library/modul yang dibutuhkan] from = ambil dari modul/paket | pathlib = pengenal/atribut 'pathlib' | import = muat library/modul | Path = kelas pengelola path file/folder dari pathlib
import pandas as pd  # [Alur: Muat library/modul yang dibutuhkan] import = muat library/modul | pandas = pengenal/atribut 'pandas' | as = beri nama alias/singkatan | pd = alias pandas

def cari_data(nama_file):  # [Alur: Siapkan pencari lokasi dataset] def = buat fungsi | cari_data = nama fungsi | nama_file = parameter nama file CSV/XLSX
    for folder in [  # [Alur: Telusuri kandidat folder] for = ulangi | folder = tiap lokasi | in [ = daftar folder pencarian
        Path("."),  # [Alur: Cek folder kerja aktif] Path('.') = direktori kerja terminal saat ini
        Path(__file__).parent,  # [Alur: Cek folder skrip] __file__ = lokasi skrip ini | .parent = folder tempat skrip berada
        Path("data_praktik"),  # [Alur: Cek subfolder data_praktik] Path('data_praktik') = folder data_praktik di direktori aktif
        Path(__file__).resolve().parents[1] / "data_praktik",  # [Alur: Cek data_praktik di induk 1] resolve().parents[1] = naik 1 folder ke Latihan2 lalu masuk data_praktik
        Path(__file__).resolve().parents[2] / "data_praktik",  # [Alur: Cek data_praktik di induk 2] resolve().parents[2] = naik 2 folder ke folder proyek utama lalu masuk data_praktik
    ]:  # [Alur: Tutup list dan mulai blok] akhiri list lalu ':' memulai badan perulangan/fungsi
        calon = folder / nama_file  # [Alur: Bentuk path kandidat file] calon = variabel path | folder / nama_file = gabungkan path folder dan nama file
        if calon.exists():  # [Alur: Cek keberadaan file] if = jika | calon.exists() = file benar-benar ada di disk
            return calon  # [Alur: Kembalikan path yang ditemukan] return = kembalikan nilai | calon = path file yang valid
    return Path(nama_file)  # [Alur: Fallback jika belum ketemu] return = kembalikan | Path(nama_file) = path standar agar pesan error tetap jelas

# LANGKAH 1: MUAT DAN KENALI DATA
df = pd.read_csv(cari_data("transaksi_minangmart_2025.csv"))  # [Alur: Baca file dataset ke dalam DataFrame] df = variabel DataFrame utama | = (isi/simpan nilai ke variabel) | pd = alias pandas | read_csv() = baca file CSV menjadi DataFrame | cari_data = pengenal/atribut 'cari_data' | "transaksi_minangmart_2025.csv" = teks/format
print("Ukuran:", df.shape)  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | "Ukuran:" = teks/format | df = variabel DataFrame utama | shape = pengenal/atribut 'shape'
print(df.head())  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | df = variabel DataFrame utama | head() = ambil beberapa baris pertama

# LANGKAH 2: PERIKSA NILAI KOSONG
print(df.isna().sum())  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | df = variabel DataFrame utama | isna() = deteksi nilai kosong (NaN) | sum() = jumlahkan seluruh nilai

# LANGKAH 3: PERIKSA DUPLIKAT
print("Baris duplikat:", df.duplicated().sum())  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | "Baris duplikat:" = teks/format | df = variabel DataFrame utama | duplicated() = cek baris yang terduplikat | sum() = jumlahkan seluruh nilai

# LANGKAH 4: PERIKSA NILAI TIDAK WAJAR
print(df["qty"].describe())  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | df = variabel DataFrame utama | "qty" = teks/format | describe() = tampilkan ringkasan statistik deskriptif
print("qty <= 0 :", (df["qty"] <= 0).sum(), "baris")  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | "qty <= 0 :" = teks/format | df = variabel DataFrame utama | "qty" = teks/format | <= (lebih kecil atau sama dengan) | 0 = angka 0 | sum() = jumlahkan seluruh nilai | "baris" = teks/format
print("qty > 100 :", (df["qty"] > 100).sum(), "baris")  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | "qty > 100 :" = teks/format | df = variabel DataFrame utama | "qty" = teks/format | > (lebih besar dari) | 100 = angka 100 | sum() = jumlahkan seluruh nilai | "baris" = teks/format

# LANGKAH 5: PERIKSA FORMAT TANGGAL
bukan_iso = ~df["tanggal"].str.match(r"^\d{4}-\d{2}-\d{2}$")  # [Alur: Simpan/proses hasil ke variabel bukan_iso] bukan_iso = mask boolean tanggal yang tidak berformat YYYY-MM-DD | = (isi/simpan nilai ke variabel) | ~ (negasi / kebalikan kondisi boolean) | df = variabel DataFrame utama | "tanggal" = teks/format | str() = ubah ke teks (string) | match() = cocokkan pola regex dari awal teks | r"^\d{4}-\d{2}-\d{2}$" = teks/format
print("Tanggal format lain:", bukan_iso.sum())  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | "Tanggal format lain:" = teks/format | bukan_iso = mask boolean tanggal yang tidak berformat YYYY-MM-DD | sum() = jumlahkan seluruh nilai
print(df.loc[bukan_iso, "tanggal"].head(3).tolist())  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | df = variabel DataFrame utama | loc = pengenal/atribut 'loc' | bukan_iso = mask boolean tanggal yang tidak berformat YYYY-MM-DD | "tanggal" = teks/format | head() = ambil beberapa baris pertama | 3 = angka 3 | tolist() = ubah Series/array menjadi list Python

# LANGKAH 6: PERIKSA KONSISTENSI TEKS
print(df["metode_bayar"].value_counts())  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | df = variabel DataFrame utama | "metode_bayar" = teks/format | value_counts() = hitung frekuensi kemunculan tiap nilai

# LANGKAH 7: CATAT ANGKA SEBELUM DIBERSIHKAN
df["total"] = df["qty"] * df["harga_satuan"] * (1 - df["diskon_pct"] / 100)  # [Alur: Simpan/proses hasil ke variabel df["total"]] df = variabel DataFrame utama | "total" = teks/format | = (isi/simpan nilai ke variabel) | "qty" = teks/format | * (kali / ulang teks) | "harga_satuan" = teks/format | 1 = angka 1 | - (kurang) | "diskon_pct" = teks/format | / (bagi hasil desimal) | 100 = angka 100
total_kotor = df["total"].sum()  # [Alur: Simpan/proses hasil ke variabel total_kotor] total_kotor = total penjualan sebelum data dibersihkan | = (isi/simpan nilai ke variabel) | df = variabel DataFrame utama | "total" = teks/format | sum() = jumlahkan seluruh nilai
print(f"Total penjualan (data kotor): Rp{total_kotor:,.0f}")  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | f"..." = f-string (sisipkan nilai variabel dalam {...}) | total_kotor = total penjualan sebelum data dibersihkan

# LANGKAH 8: BERSIHKAN HAPUS DUPLIKAT
bersih = df.drop_duplicates().copy()  # [Alur: Bersihkan dan seragamkan data] bersih = DataFrame hasil pembersihan | = (isi/simpan nilai ke variabel) | df = variabel DataFrame utama | drop_duplicates() = hapus baris duplikat yang persis sama | copy = pengenal/atribut 'copy'
print("Sebelum:", len(df), "baris | Sesudah:", len(bersih), "baris")  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | "Sebelum:" = teks/format | len() = hitung jumlah elemen/panjang | df = variabel DataFrame utama | "baris | Sesudah:" = teks/format | bersih = DataFrame hasil pembersihan | "baris" = teks/format

# LANGKAH 9: BERSIHKAN SERAGAMKAN TEKS
peta = {"qris": "QRIS", "tunai": "Tunai", "debit": "Debit"}  # [Alur: Simpan/proses hasil ke variabel peta] peta = dictionary pemetaan teks standar metode bayar | = (isi/simpan nilai ke variabel) | "qris" = teks/format | "QRIS" = teks/format | "tunai" = teks/format | "Tunai" = teks/format | "debit" = teks/format | "Debit" = teks/format
bersih["metode_bayar"] = bersih["metode_bayar"].str.strip().str.lower().map(peta)  # [Alur: Bersihkan dan seragamkan data] bersih = DataFrame hasil pembersihan | "metode_bayar" = teks/format | = (isi/simpan nilai ke variabel) | str() = ubah ke teks (string) | strip() = hapus spasi/baris baru di awal dan akhir teks | lower() = ubah semua huruf menjadi huruf kecil | map() = petakan nilai sesuai kamus/fungsi | peta = dictionary pemetaan teks standar metode bayar
print(bersih["metode_bayar"].value_counts())  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | bersih = DataFrame hasil pembersihan | "metode_bayar" = teks/format | value_counts() = hitung frekuensi kemunculan tiap nilai

# LANGKAH 10: BERSIHKAN QTY KOSONG DAN TIDAK WAJAR
awal = len(bersih)  # [Alur: Simpan/proses hasil ke variabel awal] awal = jumlah baris sebelum penyaringan | = (isi/simpan nilai ke variabel) | len() = hitung jumlah elemen/panjang | bersih = DataFrame hasil pembersihan
bersih = bersih.dropna(subset=["qty"])  # [Alur: Bersihkan dan seragamkan data] bersih = DataFrame hasil pembersihan | = (isi/simpan nilai ke variabel) | dropna() = hapus baris yang memiliki nilai kosong | subset = kolom spesifik yang diperiksa | "qty" = teks/format
bersih = bersih[(bersih["qty"] > 0) & (bersih["qty"] <= 100)].copy()  # [Alur: Simpan/proses hasil ke variabel bersih] bersih = DataFrame hasil pembersihan | = (isi/simpan nilai ke variabel) | "qty" = teks/format | > (lebih besar dari) | 0 = angka 0 | & (irisan kondisi DAN antar-Series) | <= (lebih kecil atau sama dengan) | 100 = angka 100 | copy = pengenal/atribut 'copy'
bersih["qty"] = bersih["qty"].astype(int)  # [Alur: Bersihkan dan seragamkan data] bersih = DataFrame hasil pembersihan | "qty" = teks/format | = (isi/simpan nilai ke variabel) | astype() = ubah tipe data kolom | int() = ubah ke bilangan bulat
print("Baris dikeluarkan:", awal - len(bersih))  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | "Baris dikeluarkan:" = teks/format | awal = jumlah baris sebelum penyaringan | - (kurang) | len() = hitung jumlah elemen/panjang | bersih = DataFrame hasil pembersihan
print("Sisa baris :", len(bersih))  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | "Sisa baris :" = teks/format | len() = hitung jumlah elemen/panjang | bersih = DataFrame hasil pembersihan

# LANGKAH 11: BERSIHKAN SERAGAMKAN TANGGAL
bersih["tanggal"] = pd.to_datetime(bersih["tanggal"], format="mixed", dayfirst=True)  # [Alur: Bersihkan dan seragamkan data] bersih = DataFrame hasil pembersihan | "tanggal" = teks/format | = (isi/simpan nilai ke variabel) | pd = alias pandas | to_datetime() = konversi teks menjadi tipe tanggal/waktu | format = pola format penulisan tanggal | "mixed" = teks/format | dayfirst = True artinya format tanggal mendahulukan hari (DD/MM/YYYY) | True = nilai logika benar
print(bersih["tanggal"].min().date(), "s.d.", bersih["tanggal"].max().date())  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | bersih = DataFrame hasil pembersihan | "tanggal" = teks/format | min() = cari nilai minimum | date = pengenal/atribut 'date' | "s.d." = teks/format | max() = cari nilai maksimum
print("Jumlah bulan:", bersih["tanggal"].dt.month.nunique())  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | "Jumlah bulan:" = teks/format | bersih = DataFrame hasil pembersihan | "tanggal" = teks/format | dt = pengenal/atribut 'dt' | month = pengenal/atribut 'month' | nunique() = hitung jumlah nilai unik

# LANGKAH 12: BANDINGKAN SESUDAH DIBERSIHKAN DAN SIMPAN
bersih["total"] = bersih["qty"] * bersih["harga_satuan"] * (1 - bersih["diskon_pct"] / 100)  # [Alur: Simpan/proses hasil ke variabel bersih["total"]] bersih = DataFrame hasil pembersihan | "total" = teks/format | = (isi/simpan nilai ke variabel) | "qty" = teks/format | * (kali / ulang teks) | "harga_satuan" = teks/format | 1 = angka 1 | - (kurang) | "diskon_pct" = teks/format | / (bagi hasil desimal) | 100 = angka 100
total_bersih = bersih["total"].sum()  # [Alur: Simpan/proses hasil ke variabel total_bersih] total_bersih = total penjualan setelah data dibersihkan | = (isi/simpan nilai ke variabel) | bersih = DataFrame hasil pembersihan | "total" = teks/format | sum() = jumlahkan seluruh nilai
print(f"Total data kotor : Rp{total_kotor:,.0f}")  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | f"..." = f-string (sisipkan nilai variabel dalam {...}) | total_kotor = total penjualan sebelum data dibersihkan
print(f"Total data bersih: Rp{total_bersih:,.0f}")  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | f"..." = f-string (sisipkan nilai variabel dalam {...}) | total_bersih = total penjualan setelah data dibersihkan
print(f"Selisih : Rp{total_bersih - total_kotor:,.0f}")  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | f"..." = f-string (sisipkan nilai variabel dalam {...}) | total_bersih = total penjualan setelah data dibersihkan | - (kurang) | total_kotor = total penjualan sebelum data dibersihkan
output_csv = Path(__file__).with_name("transaksi_bersih.csv")  # [Alur: Simpan/proses hasil ke variabel output_csv] output_csv = pengenal/atribut 'output_csv' | = (isi/simpan nilai ke variabel) | Path = kelas pengelola path file/folder dari pathlib | __file__ = lokasi file skrip Python ini | with_name() = ganti nama file pada path di folder yang sama | "transaksi_bersih.csv" = teks/format
bersih.to_csv(output_csv, index=False)  # [Alur: Simpan hasil olahan ke file/database] bersih = DataFrame hasil pembersihan | to_csv() = simpan DataFrame ke file CSV | output_csv = pengenal/atribut 'output_csv' | index = pengaturan penyertaan indeks saat simpan/tampil | = (isi/simpan nilai ke variabel) | False = nilai logika salah
print("Data bersih disimpan:", bersih.shape)  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | "Data bersih disimpan:" = teks/format | bersih = DataFrame hasil pembersihan | shape = pengenal/atribut 'shape'


# TUGAS MANDIRI: PERIKSA KUALITAS PELANGGAN.CSV
pel = pd.read_csv(cari_data("pelanggan.csv"))  # [Alur: Baca file dataset ke dalam DataFrame] pel = DataFrame data pelanggan | = (isi/simpan nilai ke variabel) | pd = alias pandas | read_csv() = baca file CSV menjadi DataFrame | cari_data = pengenal/atribut 'cari_data' | "pelanggan.csv" = teks/format
print("=== Ukuran Data Pelanggan ===")  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | "=== Ukuran Data Pelanggan ===" = teks/format
print(pel.shape)  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | pel = DataFrame data pelanggan | shape = pengenal/atribut 'shape'
print("\n=== Nilai Kosong per Kolom ===")  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar
print(pel.isna().sum())  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | pel = DataFrame data pelanggan | isna() = deteksi nilai kosong (NaN) | sum() = jumlahkan seluruh nilai
print("\n=== Jumlah Baris Duplikat ===")  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar
print("Duplikat penuh:", pel.duplicated().sum())  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | "Duplikat penuh:" = teks/format | pel = DataFrame data pelanggan | duplicated() = cek baris yang terduplikat | sum() = jumlahkan seluruh nilai
print("Duplikat id_pelanggan:", pel["id_pelanggan"].duplicated().sum())  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | "Duplikat id_pelanggan:" = teks/format | pel = DataFrame data pelanggan | "id_pelanggan" = teks/format | duplicated() = cek baris yang terduplikat | sum() = jumlahkan seluruh nilai
print("\n=== Variasi Penulisan Kota ===")  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar
print(pel["kota"].value_counts(dropna=False))  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | pel = DataFrame data pelanggan | "kota" = teks/format | value_counts() = hitung frekuensi kemunculan tiap nilai | dropna() = hapus baris yang memiliki nilai kosong | = (isi/simpan nilai ke variabel) | False = nilai logika salah
