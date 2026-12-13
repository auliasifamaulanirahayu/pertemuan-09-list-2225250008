# Pertemuan 09 - List dan Pengolahan Data Numerik

Nama  : Aulia Sifa Maulani Rahayu
NIM   : 2225250008
Kelas : 3A

## Tujuan
Mengolah kumpulan data numerik dengan list Python: akses indeks, slicing,
manipulasi elemen, perulangan, agregasi, dan fungsi.

## Struktur Program
- `latihan/01_buat_list.py` : membuat list dan menampilkan banyak elemen.
- `latihan/02_indeks_slicing.py` : indeks positif/negatif dan slicing.
- `latihan/03_manipulasi_list.py` : ubah, append, insert, remove.
- `latihan/04_agregasi_nilai.py` : total, rata-rata, minimum, maksimum.
- `latihan/05_filter_kelulusan.py` : menyaring nilai >= 60 dengan perulangan.
- `latihan/06_fungsi_statistik.py` : fungsi `rata_rata` dengan penanganan list kosong.
- `praktik/analisis_nilai_mahasiswa.py` : program analisis nilai (fungsi `rata_rata`, `nilai_lulus`).
- `praktik/uji_test_case.py` : menjalankan test case wajib.

## Cara Menjalankan
```
python3 praktik/analisis_nilai_mahasiswa.py
python3 praktik/uji_test_case.py
```
(Di Windows gunakan `python`.)

## Algoritma

1. Simpan 10 nilai mahasiswa ke dalam sebuah list.
2. Hitung statistik: total dengan `sum()`, rata-rata = total / `len()` (0 jika list kosong), nilai terkecil dengan `min()`, dan terbesar dengan `max()`.
3. Saring nilai lulus: telusuri list dengan perulangan, masukkan nilai >= 60 ke list baru dengan `append()`.
4. Tampilkan ringkasan statistik dan jumlah lulus/belum lulus.
5. Peragakan operasi dasar list pada salinan data: akses indeks `[0]` dan `[-1]`, `append()`, `remove()`, lalu `sort()` naik dan turun.

## Contoh Masukan

`nilai = [78, 55, 90, 67, 60, 82, 45, 71, 88, 59]`

## Contoh Keluaran

```
========================================
ANALISIS NILAI MAHASISWA
========================================
Data         : [78, 55, 90, 67, 60, 82, 45, 71, 88, 59]
Banyak data  : 10
Total        : 695
Rata-rata    : 69.50
Minimum      : 45
Maksimum     : 90
Batas lulus  : 60
Nilai lulus  : [78, 90, 67, 60, 82, 71, 88]
Jumlah lulus : 7
Belum lulus  : 3

OPERASI DASAR LIST
----------------------------------------
Nilai pertama (indeks 0)  : 78
Nilai terakhir (indeks -1): 59
Setelah append(85)        : [78, 55, 90, 67, 60, 82, 45, 71, 88, 59, 85]
Setelah remove(45)        : [78, 55, 90, 67, 60, 82, 71, 88, 59, 85]
Setelah sort() naik       : [55, 59, 60, 67, 71, 78, 82, 85, 88, 90]
Setelah sort() turun      : [90, 88, 85, 82, 78, 71, 67, 60, 59, 55]
``` 

## Test Case
| Data | Yang diperiksa | Harapan | Aktual | Status |
|---|---|---|---|---|
| [60, 70, 80] | Rata-rata | 70.00 | 70.00 | Lulus |
| [60, 70, 80] | Min / maks | 60 / 80 | 60 / 80 | Lulus |
| [60, 70, 80] | Jumlah lulus | 3 | 3 | Lulus |
| [59, 60, 61] | Batas kelulusan | 2 lulus | 2 | Lulus |
| [] | rata_rata list kosong | Tidak error | 0 | Lulus |

## Refleksi
- Yang saya pahami: indeks list dimulai dari 0, dan pada slicing `a[1:4]`
  indeks 4 tidak ikut diambil. 
- saya sempat lupa bahwa remove() menghapus berdasarkan nilai, bukan indeks, jadi saya memakai pop() untuk menghapus berdasarkan indeks.

## Sumber dan Bantuan
Dokumentasi Python 3, bahan ajar Pertemuan 09, dan bantuan AI (Claude) untuk
menyusun draf kode; kode telah saya jalankan dan pelajari. 
