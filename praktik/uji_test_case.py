# Menjalankan test case wajib untuk praktik
from analisis_nilai_mahasiswa import rata_rata, nilai_lulus

kasus = [
    ("[60,70,80] rata-rata",  f"{rata_rata([60, 70, 80]):.2f}", "70.00"),
    ("[60,70,80] min/maks",   f"{min([60, 70, 80])} / {max([60, 70, 80])}", "60 / 80"),
    ("[60,70,80] jml lulus",  len(nilai_lulus([60, 70, 80])), 3),
    ("[59,60,61] jml lulus",  len(nilai_lulus([59, 60, 61])), 2),
    ("[] rata-rata (aman)",   rata_rata([]), 0),
]

for nama, aktual, harapan in kasus:
    status = "LULUS" if aktual == harapan else "GAGAL"
    print(f"{nama:24} harapan={harapan!s:8} aktual={aktual!s:8} -> {status}")
