# [ALUR LOGIKA FILE]: Jobsheet 9: Analisis Data dengan Python (Pandas, NumPy, Matplotlib) - Gabungan Semua Langkah

from pathlib import Path  # [Alur: Muat library/modul yang dibutuhkan] from = ambil dari modul/paket | pathlib = pengenal/atribut 'pathlib' | import = muat library/modul | Path = kelas pengelola path file/folder dari pathlib
import pandas as pd  # [Alur: Muat library/modul yang dibutuhkan] import = muat library/modul | pandas = pengenal/atribut 'pandas' | as = beri nama alias/singkatan | pd = alias pandas
import numpy as np  # [Alur: Muat library/modul yang dibutuhkan] import = muat library/modul | numpy = pengenal/atribut 'numpy' | as = beri nama alias/singkatan | np = alias numpy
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

# LANGKAH 1: MUAT TIGA TABEL
trx = pd.read_csv(cari_data("transaksi_bersih.csv"), parse_dates=["tanggal"])  # [Alur: Baca file dataset ke dalam DataFrame] trx = DataFrame data transaksi | = (isi/simpan nilai ke variabel) | pd = alias pandas | read_csv() = baca file CSV menjadi DataFrame | cari_data = pengenal/atribut 'cari_data' | "transaksi_bersih.csv" = teks/format | parse_dates = kolom yang otomatis dibaca sebagai tanggal | "tanggal" = teks/format
produk = pd.read_csv(cari_data("produk.csv"))  # [Alur: Baca file dataset ke dalam DataFrame] produk = variabel/DataFrame data produk | = (isi/simpan nilai ke variabel) | pd = alias pandas | read_csv() = baca file CSV menjadi DataFrame | cari_data = pengenal/atribut 'cari_data' | "produk.csv" = teks/format
toko = pd.read_csv(cari_data("toko.csv"))  # [Alur: Baca file dataset ke dalam DataFrame] toko = DataFrame data toko | = (isi/simpan nilai ke variabel) | pd = alias pandas | read_csv() = baca file CSV menjadi DataFrame | cari_data = pengenal/atribut 'cari_data' | "toko.csv" = teks/format
print(trx.shape, produk.shape, toko.shape)  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | trx = DataFrame data transaksi | shape = pengenal/atribut 'shape' | produk = variabel/DataFrame data produk | toko = DataFrame data toko
print(produk.head(3))  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | produk = variabel/DataFrame data produk | head() = ambil beberapa baris pertama | 3 = angka 3

# LANGKAH 2: GABUNGKAN TABEL (MERGE)
data = (  # [Alur: Simpan/proses hasil ke variabel data] data = variabel penampung data/DataFrame gabungan | = (isi/simpan nilai ke variabel)
    trx.merge(produk, on="id_produk", how="left")  # [Alur: Gabungkan tabel menggunakan merge] trx = DataFrame data transaksi | merge() = gabungkan dua tabel berdasarkan kolom kunci | produk = variabel/DataFrame data produk | on = nama kolom kunci untuk penggabungan | = (isi/simpan nilai ke variabel) | "id_produk" = teks/format | how = metode penggabungan tabel (left = pertahankan tabel kiri) | "left" = teks/format
    .merge(toko[["id_toko", "nama_toko", "kota"]], on="id_toko", how="left")  # [Alur: Gabungkan tabel menggunakan merge] merge() = gabungkan dua tabel berdasarkan kolom kunci | toko = DataFrame data toko | "id_toko" = teks/format | "nama_toko" = teks/format | "kota" = teks/format | on = nama kolom kunci untuk penggabungan | = (isi/simpan nilai ke variabel) | how = metode penggabungan tabel (left = pertahankan tabel kiri) | "left" = teks/format
)  # [Alur: Tutup kurung ekspresi/fungsi] menandai akhir blok argumen atau pengelompokan
print(data.shape)  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | data = variabel penampung data/DataFrame gabungan | shape = pengenal/atribut 'shape'
print(data[["tanggal", "nama_produk", "kategori", "kota", "qty", "total"]].head())  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | data = variabel penampung data/DataFrame gabungan | "tanggal" = teks/format | "nama_produk" = teks/format | "kategori" = teks/format | "kota" = teks/format | "qty" = teks/format | "total" = teks/format | head() = ambil beberapa baris pertama

# LANGKAH 3: HITUNG LABA DENGAN NUMPY
data["laba"] = data["total"] - data["qty"] * data["harga_modal"]  # [Alur: Simpan/proses hasil ke variabel data["laba"]] data = variabel penampung data/DataFrame gabungan | "laba" = teks/format | = (isi/simpan nilai ke variabel) | "total" = teks/format | - (kurang) | "qty" = teks/format | * (kali / ulang teks) | "harga_modal" = teks/format
data["besar"] = np.where(data["total"] >= 100000, "Ya", "Tidak")  # [Alur: Simpan/proses hasil ke variabel data["besar"]] data = variabel penampung data/DataFrame gabungan | "besar" = teks/format | = (isi/simpan nilai ke variabel) | np = alias numpy | np.where() = logika kondisi vektor (jika benar, nilai A, selain itu B) | "total" = teks/format | >= (lebih besar atau sama dengan) | 100000 = angka 100000 | "Ya" = teks/format | "Tidak" = teks/format
print("Total laba :", f"Rp{data['laba'].sum():,.0f}")  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | "Total laba :" = teks/format | f"..." = f-string (sisipkan nilai variabel dalam {...}) | data = variabel penampung data/DataFrame gabungan | 'laba' = teks/format | sum() = jumlahkan seluruh nilai
print("Margin laba :", f"{data['laba'].sum() / data['total'].sum() * 100:.1f}%")  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | "Margin laba :" = teks/format | f"..." = f-string (sisipkan nilai variabel dalam {...}) | data = variabel penampung data/DataFrame gabungan | 'laba' = teks/format | sum() = jumlahkan seluruh nilai | / (bagi hasil desimal) | 'total' = teks/format | * (kali / ulang teks) | 100 = angka 100
print(data["besar"].value_counts())  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | data = variabel penampung data/DataFrame gabungan | "besar" = teks/format | value_counts() = hitung frekuensi kemunculan tiap nilai

# LANGKAH 4: RINGKAS PER KATEGORI (GROUPBY)
kat = (  # [Alur: Simpan/proses hasil ke variabel kat] kat = ringkasan agregasi per kategori | = (isi/simpan nilai ke variabel)
    data.groupby("kategori")  # [Alur: Kelompokkan dan ringkas data] data = variabel penampung data/DataFrame gabungan | groupby() = kelompokkan baris berdasarkan kolom | "kategori" = teks/format
    .agg(  # [Alur: Kelompokkan dan ringkas data] agg() = lakukan beberapa fungsi agregasi sekaligus
        pendapatan=("total", "sum"),  # [Alur: Simpan/proses hasil ke variabel pendapatan] pendapatan = pengenal/atribut 'pendapatan' | = (isi/simpan nilai ke variabel) | "total" = teks/format | "sum" = teks/format
        laba=("laba", "sum"),  # [Alur: Simpan/proses hasil ke variabel laba] laba = pengenal/atribut 'laba' | = (isi/simpan nilai ke variabel) | "laba" = teks/format | "sum" = teks/format
        transaksi=("id_transaksi", "count"),  # [Alur: Simpan/proses hasil ke variabel transaksi] transaksi = pengenal/atribut 'transaksi' | = (isi/simpan nilai ke variabel) | "id_transaksi" = teks/format | "count" = teks/format
    )  # [Alur: Tutup kurung ekspresi/fungsi] menandai akhir blok argumen atau pengelompokan
    .sort_values("pendapatan", ascending=False)  # [Alur: Simpan/proses hasil ke variabel .sort_values("pendapatan", ascending] sort_values() = urutkan data berdasarkan nilai | "pendapatan" = teks/format | ascending = arah urutan (False = dari terbesar ke terkecil) | = (isi/simpan nilai ke variabel) | False = nilai logika salah
)  # [Alur: Tutup kurung ekspresi/fungsi] menandai akhir blok argumen atau pengelompokan
kat["margin_%"] = (kat["laba"] / kat["pendapatan"] * 100).round(1)  # [Alur: Simpan/proses hasil ke variabel kat["margin_%"]] kat = ringkasan agregasi per kategori | "margin_%" = teks/format | = (isi/simpan nilai ke variabel) | "laba" = teks/format | / (bagi hasil desimal) | "pendapatan" = teks/format | * (kali / ulang teks) | 100 = angka 100 | round() = bulatkan angka desimal | 1 = angka 1
print((kat.assign(pendapatan=kat["pendapatan"] / 1e6, laba=kat["laba"] / 1e6)).round(1))  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | kat = ringkasan agregasi per kategori | assign() = buat/timpa kolom sementara pada DataFrame | pendapatan = pengenal/atribut 'pendapatan' | = (isi/simpan nilai ke variabel) | "pendapatan" = teks/format | / (bagi hasil desimal) | 1e6 = angka 1e6 | laba = pengenal/atribut 'laba' | "laba" = teks/format | round() = bulatkan angka desimal | 1 = angka 1

# LANGKAH 5: TABEL PIVOT BULAN X TOKO
data["bulan"] = data["tanggal"].dt.to_period("M").astype(str)  # [Alur: Bersihkan dan seragamkan data] data = variabel penampung data/DataFrame gabungan | "bulan" = teks/format | = (isi/simpan nilai ke variabel) | "tanggal" = teks/format | dt = pengenal/atribut 'dt' | to_period() = ubah tanggal menjadi periode (mis. bulan) | "M" = teks/format | astype() = ubah tipe data kolom | str() = ubah ke teks (string)
pv = data.pivot_table(index="bulan", columns="kota", values="total", aggfunc="sum")  # [Alur: Kelompokkan dan ringkas data] pv = tabel pivot (pivot table) | = (isi/simpan nilai ke variabel) | data = variabel penampung data/DataFrame gabungan | pivot_table() = buat tabel silang/rekap multidimensi | index = pengaturan penyertaan indeks saat simpan/tampil | "bulan" = teks/format | columns = kolom yang dijadikan header kolom pivot / kolom yang dibuang | "kota" = teks/format | values = kolom nilai yang dihitung pada pivot table | "total" = teks/format | aggfunc = fungsi agregasi pada pivot table | "sum" = teks/format
print((pv / 1e6).round(1))  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | pv = tabel pivot (pivot table) | / (bagi hasil desimal) | 1e6 = angka 1e6 | round() = bulatkan angka desimal | 1 = angka 1

# LANGKAH 6: VISUALISASI TREN PER TOKO
ax = (pv / 1e6).plot(figsize=(7.5, 3.8), marker="o")  # [Alur: Gambar visualisasi grafik dari data] ax = objek area sumbu/grafik Matplotlib | = (isi/simpan nilai ke variabel) | pv = tabel pivot (pivot table) | / (bagi hasil desimal) | 1e6 = angka 1e6 | plot() = gambar grafik garis | figsize = ukuran gambar (lebar, tinggi) dalam inci | 7.5 = angka 7.5 | 3.8 = angka 3.8 | marker = bentuk penanda titik pada grafik garis | "o" = teks/format
ax.set_title("Pendapatan bulanan per kota toko")  # [Alur: Atur label, judul, atau tata letak grafik] ax = objek area sumbu/grafik Matplotlib | set_title() = beri judul pada sumbu/axes
ax.set_ylabel("Juta Rp")  # [Alur: Atur label, judul, atau tata letak grafik] ax = objek area sumbu/grafik Matplotlib | set_ylabel() = beri label sumbu Y pada axes | "Juta Rp" = teks/format
ax.set_xlabel("")  # [Alur: Atur label, judul, atau tata letak grafik] ax = objek area sumbu/grafik Matplotlib | set_xlabel() = beri label sumbu X pada axes | "" = teks/format
ax.grid(alpha=0.3)  # [Alur: Atur label, judul, atau tata letak grafik] ax = objek area sumbu/grafik Matplotlib | grid() = tampilkan garis kisi bantu | alpha = tingkat transparansi (0-1) | = (isi/simpan nilai ke variabel) | 0.3 = angka 0.3
plt.xticks(rotation=45)  # [Alur: Atur label, judul, atau tata letak grafik] plt = alias matplotlib.pyplot | xticks() = atur tampilan label sumbu X | rotation = sudut kemiringan label sumbu (derajat) | = (isi/simpan nilai ke variabel) | 45 = angka 45
plt.tight_layout()  # [Alur: Atur label, judul, atau tata letak grafik] plt = alias matplotlib.pyplot | tight_layout() = rapikan jarak elemen grafik otomatis
plt.show()  # [Alur: Tampilkan, simpan, atau tutup grafik] plt = alias matplotlib.pyplot | show() = tampilkan jendela grafik

# LANGKAH 7: PRODUK TERLARIS
top5 = data.groupby("nama_produk")["total"].sum().nlargest(5)  # [Alur: Kelompokkan dan ringkas data] top5 = 5 produk teratas | = (isi/simpan nilai ke variabel) | data = variabel penampung data/DataFrame gabungan | groupby() = kelompokkan baris berdasarkan kolom | "nama_produk" = teks/format | "total" = teks/format | sum() = jumlahkan seluruh nilai | nlargest() = ambil N nilai terbesar | 5 = angka 5
print((top5 / 1e6).round(2))  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | top5 = 5 produk teratas | / (bagi hasil desimal) | 1e6 = angka 1e6 | round() = bulatkan angka desimal | 2 = angka 2
plt.figure(figsize=(7.5, 3.4))  # [Alur: Buat kanvas grafik baru] plt = alias matplotlib.pyplot | figure() = buat kanvas grafik baru | figsize = ukuran gambar (lebar, tinggi) dalam inci | = (isi/simpan nilai ke variabel) | 7.5 = angka 7.5 | 3.4 = angka 3.4
plt.barh(top5.index[::-1], top5.values[::-1] / 1e6, color="#C55A11")  # [Alur: Gambar visualisasi grafik dari data] plt = alias matplotlib.pyplot | barh() = gambar grafik batang horizontal | top5 = 5 produk teratas | index = pengaturan penyertaan indeks saat simpan/tampil | - (kurang) | 1 = angka 1 | values = kolom nilai yang dihitung pada pivot table | / (bagi hasil desimal) | 1e6 = angka 1e6 | color = kode warna grafik | = (isi/simpan nilai ke variabel) | "#C55A11" = teks/format
plt.title("Lima produk dengan pendapatan terbesar 2025")  # [Alur: Atur label, judul, atau tata letak grafik] plt = alias matplotlib.pyplot | title() = beri judul grafik
plt.xlabel("Juta Rp")  # [Alur: Atur label, judul, atau tata letak grafik] plt = alias matplotlib.pyplot | xlabel() = beri label sumbu X | "Juta Rp" = teks/format
plt.tight_layout()  # [Alur: Atur label, judul, atau tata letak grafik] plt = alias matplotlib.pyplot | tight_layout() = rapikan jarak elemen grafik otomatis
plt.show()  # [Alur: Tampilkan, simpan, atau tutup grafik] plt = alias matplotlib.pyplot | show() = tampilkan jendela grafik


# TUGAS MANDIRI: PENDAPATAN PER METODE BAYAR PER KOTA
ringkasan = data.pivot_table(  # [Alur: Kelompokkan dan ringkas data] ringkasan = pengenal/atribut 'ringkasan' | = (isi/simpan nilai ke variabel) | data = variabel penampung data/DataFrame gabungan | pivot_table() = buat tabel silang/rekap multidimensi
    index="kota",  # [Alur: Simpan/proses hasil ke variabel index] index = pengaturan penyertaan indeks saat simpan/tampil | = (isi/simpan nilai ke variabel) | "kota" = teks/format
    columns="metode_bayar",  # [Alur: Simpan/proses hasil ke variabel columns] columns = kolom yang dijadikan header kolom pivot / kolom yang dibuang | = (isi/simpan nilai ke variabel) | "metode_bayar" = teks/format
    values="total",  # [Alur: Simpan/proses hasil ke variabel values] values = kolom nilai yang dihitung pada pivot table | = (isi/simpan nilai ke variabel) | "total" = teks/format
    aggfunc="sum",  # [Alur: Simpan/proses hasil ke variabel aggfunc] aggfunc = fungsi agregasi pada pivot table | = (isi/simpan nilai ke variabel) | "sum" = teks/format
    fill_value=0,  # [Alur: Simpan/proses hasil ke variabel fill_value] fill_value = nilai pengganti sel kosong pada pivot | = (isi/simpan nilai ke variabel) | 0 = angka 0
)  # [Alur: Tutup kurung ekspresi/fungsi] menandai akhir blok argumen atau pengelompokan
print("=== Pendapatan per Metode Bayar per Kota (Juta Rp) ===")  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar
print((ringkasan / 1e6).round(2))  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | ringkasan = pengenal/atribut 'ringkasan' | / (bagi hasil desimal) | 1e6 = angka 1e6 | round() = bulatkan angka desimal | 2 = angka 2
print("\n=== Rekomendasi Prioritas Metode Bayar per Kota ===")  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar
for kota in ringkasan.index:  # [Alur: Mulai perulangan for] for = perulangan untuk tiap elemen | kota = pengenal/atribut 'kota' | in = di dalam koleksi/urutan | ringkasan = pengenal/atribut 'ringkasan' | index = pengaturan penyertaan indeks saat simpan/tampil
    terbaik = ringkasan.loc[kota].idxmax()  # [Alur: Simpan/proses hasil ke variabel terbaik] terbaik = pengenal/atribut 'terbaik' | = (isi/simpan nilai ke variabel) | ringkasan = pengenal/atribut 'ringkasan' | loc = pengenal/atribut 'loc' | kota = pengenal/atribut 'kota' | idxmax() = ambil indeks/label dari nilai terbesar
    nilai = ringkasan.loc[kota, terbaik] / 1e6  # [Alur: Simpan/proses hasil ke variabel nilai] nilai = variabel nilai elemen yang sedang diproses | = (isi/simpan nilai ke variabel) | ringkasan = pengenal/atribut 'ringkasan' | loc = pengenal/atribut 'loc' | kota = pengenal/atribut 'kota' | terbaik = pengenal/atribut 'terbaik' | / (bagi hasil desimal) | 1e6 = angka 1e6
    print(f"- {kota}: Prioritaskan {terbaik} (kontribusi tertinggi Rp{nilai:.2f} juta).")  # [Alur: Tampilkan hasil ke layar/terminal] print() = cetak output ke layar | f"..." = f-string (sisipkan nilai variabel dalam {...}) | kota = pengenal/atribut 'kota' | terbaik = pengenal/atribut 'terbaik' | nilai = variabel nilai elemen yang sedang diproses
