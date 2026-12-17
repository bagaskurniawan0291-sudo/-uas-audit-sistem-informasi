# IMPLEMENTASI COBIT 2019
# Evaluasi Keamanan Sistem Informasi PPDB SMP
# Studi kasus simulasi untuk tugas Audit Sistem Informasi.
# Penilaian ini bukan audit formal atau pengukuran capability level resmi COBIT.

# Data penilaian COBIT Sistem PPDB SMP
data = [
    ["Keamanan Data Siswa", 4],
    ["Pengendalian Akses Pengguna", 3],
    ["Pencadangan Data", 3],
    ["Perlindungan Sistem", 4],
    ["Pemantauan Keamanan", 3]
]

print("HASIL PENILAIAN COBIT SISTEM PPDB SMP")
print("--------------------------------------")

for indikator, skor in data:
    print(indikator, ":", skor)


# Menghitung rata-rata penilaian
total = sum(skor for indikator, skor in data)
jumlah = len(data)

rata_rata = total / jumlah

print("Total Skor:", total)
print("Jumlah Indikator:", jumlah)
print("Nilai Rata-rata:", rata_rata)


# Menentukan kategori hasil evaluasi
if rata_rata <= 1.8:
    kategori = "Sangat Kurang"
elif rata_rata <= 2.6:
    kategori = "Kurang"
elif rata_rata <= 3.4:
    kategori = "Cukup"
elif rata_rata <= 4.2:
    kategori = "Baik"
else:
    kategori = "Sangat Baik"

print("HASIL EVALUASI SISTEM PPDB SMP")
print("--------------------------------")
print("Nilai Rata-rata :", rata_rata)
print("Kategori        :", kategori)


# Menampilkan hasil evaluasi
print("TABEL HASIL EVALUASI COBIT")
print("=" * 45)

for indikator, skor in data:
    if skor < 4:
        status = "Perlu Ditingkatkan"
    else:
        status = "Baik"

    print(indikator, "| Skor:", skor, "|", status)


# Rekomendasi Perbaikan Sistem PPDB SMP
print("REKOMENDASI PERBAIKAN SISTEM PPDB SMP")
print("=" * 50)

for indikator, skor in data:
    if skor < 4:
        print("\nIndikator:", indikator)

        if indikator == "Pengendalian Akses Pengguna":
            print("Rekomendasi: Membatasi akses sistem sesuai hak pengguna.")

        elif indikator == "Pencadangan Data":
            print("Rekomendasi: Melakukan backup data secara rutin.")

        elif indikator == "Pemantauan Keamanan":
            print("Rekomendasi: Melakukan pemantauan keamanan secara berkala.")


# Visualisasi Hasil Penilaian COBIT
print("GRAFIK HASIL EVALUASI SISTEM PPDB SMP")
print("=" * 50)

for indikator, skor in data:
    grafik = "█" * skor
    print(f"{indikator:30} | {grafik} ({skor})")

print("=" * 50)
print("Rata-rata Penilaian:", rata_rata)
print("Kategori:", kategori)
