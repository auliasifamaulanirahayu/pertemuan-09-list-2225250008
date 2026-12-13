# Praktik Pertemuan 09: Analisis Nilai Mahasiswa
# Input  : list nilai mahasiswa (minimal 10 data)
# Proses : statistik dasar + penyaringan kelulusan (batas 60)
# Output : ringkasan statistik dan informasi kelulusan

def rata_rata(data):
    """Rata-rata list numerik; mengembalikan 0 jika list kosong."""
    if len(data) == 0:
        return 0
    return sum(data) / len(data)


def nilai_lulus(data, batas=60):
    """Mengembalikan list baru berisi nilai yang >= batas."""
    hasil = []
    for x in data:
        if x >= batas:
            hasil.append(x)
    return hasil


def tampilkan_ringkasan(data, batas=60):
    lulus = nilai_lulus(data, batas)
    print("=" * 40)
    print("ANALISIS NILAI MAHASISWA")
    print("=" * 40)
    print(f"Data         : {data}")
    print(f"Banyak data  : {len(data)}")
    print(f"Total        : {sum(data)}")
    print(f"Rata-rata    : {rata_rata(data):.2f}")
    print(f"Minimum      : {min(data)}")
    print(f"Maksimum     : {max(data)}")
    print(f"Batas lulus  : {batas}")
    print(f"Nilai lulus  : {lulus}")
    print(f"Jumlah lulus : {len(lulus)}")
    print(f"Belum lulus  : {len(data) - len(lulus)}")

def operasi_dasar_list(data):
    """Memperagakan indeks, append, remove, dan sort pada salinan list."""
    salinan = data.copy()          # data asli tidak berubah
    print("\nOPERASI DASAR LIST")
    print("-" * 40)
    print(f"Nilai pertama (indeks 0)  : {salinan[0]}")
    print(f"Nilai terakhir (indeks -1): {salinan[-1]}")
    salinan.append(85)
    print(f"Setelah append(85)        : {salinan}")
    salinan.remove(45)
    print(f"Setelah remove(45)        : {salinan}")
    salinan.sort()
    print(f"Setelah sort() naik       : {salinan}")
    salinan.sort(reverse=True)
    print(f"Setelah sort() turun      : {salinan}")
if __name__ == "__main__":
    nilai = [78, 55, 90, 67, 60, 82, 45, 71, 88, 59]
    tampilkan_ringkasan(nilai)
    operasi_dasar_list(nilai) 
