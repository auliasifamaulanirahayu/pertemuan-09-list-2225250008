# Input  : list enam nilai
# Proses : akses dengan indeks positif/negatif dan slicing
# Output : elemen pertama, terakhir, tiga awal, indeks 1 sampai 3
nilai = [75, 80, 65, 90, 88, 70]
print(nilai[0])      # elemen pertama
print(nilai[-1])     # elemen terakhir
print(nilai[:3])     # tiga elemen awal
print(nilai[1:4])    # indeks 1 sampai 3 (indeks 4 tidak ikut)
