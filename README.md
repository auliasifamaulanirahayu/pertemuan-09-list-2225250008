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
  indeks 4 tidak ikut diambil. (Ganti dengan kalimat Anda sendiri.)
- Kesalahan yang diperbaiki: ... (isi dengan pengalaman Anda sendiri.)

## Sumber dan Bantuan
Dokumentasi Python 3, bahan ajar Pertemuan 09, dan bantuan AI (Claude) untuk
menyusun draf kode; kode telah saya jalankan dan pelajari. 
