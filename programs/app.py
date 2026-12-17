import streamlit as st

st.set_page_config(
    page_title="Evaluasi COBIT PPDB",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Evaluasi COBIT Sistem PPDB SMP")
st.write("Dashboard Evaluasi Tata Kelola Teknologi Informasi")

st.divider()

# Data penilaian
data = [
    ["Keamanan Data Siswa", 4],
    ["Pengendalian Akses Pengguna", 3],
    ["Pencadangan Data", 3],
    ["Perlindungan Sistem", 4],
    ["Pemantauan Keamanan", 3]
]

# Menghitung rata-rata
total = sum(item[1] for item in data)
rata_rata = total / len(data)

# Menentukan kategori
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

# Menampilkan ringkasan
col1, col2, col3 = st.columns(3)

col1.metric("Total Skor", total)
col2.metric("Nilai Rata-rata", rata_rata)
col3.metric("Kategori", kategori)

st.divider()

# Menampilkan tabel penilaian
st.subheader("Hasil Penilaian")

for indikator, skor in data:
    st.write(f"**{indikator}**")
    st.progress(skor / 5)
    st.write(f"Skor: {skor}/5")

st.divider()

# Rekomendasi perbaikan
st.subheader("Rekomendasi Perbaikan")

rekomendasi = {
    "Pengendalian Akses Pengguna":
        "Membatasi akses sistem sesuai hak pengguna.",
    "Pencadangan Data":
        "Melakukan backup data secara rutin.",
    "Pemantauan Keamanan":
        "Melakukan pemantauan keamanan secara berkala."
}

for indikator, skor in data:
    if skor < 4:
        st.warning(
            f"**{indikator}**: {rekomendasi[indikator]}"
        )

st.caption("Data merupakan simulasi untuk tugas implementasi COBIT.")
