
import streamlit as st


# ==================================
# PROGRAM AUDIT BAGAS KURNIAWAN
# EVALUASI KEAMANAN SISTEM PPDB SMP
# ==================================

def tampilkan_program_bagas_kurniawan():

    st.title("📊 Evaluasi COBIT Sistem PPDB SMP")

    st.write(
        "Dashboard Evaluasi Tata Kelola "
        "Teknologi Informasi"
    )

    st.caption(
        "Program ini menggunakan data simulasi "
        "untuk tugas Audit Sistem Informasi."
    )

    st.divider()

    # ==================================
    # DATA PENILAIAN
    # ==================================

    data = [
        ["Keamanan Data Siswa", 4],
        ["Pengendalian Akses Pengguna", 3],
        ["Pencadangan Data", 3],
        ["Perlindungan Sistem", 4],
        ["Pemantauan Keamanan", 3]
    ]

    # ==================================
    # PERHITUNGAN NILAI
    # ==================================

    total = sum(item[1] for item in data)

    rata_rata = total / len(data)

    # ==================================
    # MENENTUKAN KATEGORI
    # ==================================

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

    # ==================================
    # RINGKASAN HASIL
    # ==================================

    st.subheader("Ringkasan Hasil Evaluasi")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Skor", total)

    col2.metric(
        "Nilai Rata-rata",
        f"{rata_rata:.2f}"
    )

    col3.metric("Kategori", kategori)

    st.divider()

    # ==================================
    # TABEL HASIL PENILAIAN
    # ==================================

    st.subheader("Hasil Penilaian")

    for indikator, skor in data:

        status = (
            "Perlu Ditingkatkan"
            if skor < 4
            else "Baik"
        )

        with st.container(border=True):

            col1, col2 = st.columns([3, 1])

            with col1:
                st.write(f"**{indikator}**")

            with col2:
                st.write(f"**{status}**")

            st.progress(skor / 5)

            st.caption(f"Skor: {skor}/5")

    st.divider()

    # ==================================
    # REKOMENDASI PERBAIKAN
    # ==================================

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
                f"**{indikator}**: "
                f"{rekomendasi[indikator]}"
            )

    st.divider()

    # ==================================
    # VISUALISASI HASIL
    # ==================================

    st.subheader("Grafik Hasil Evaluasi")

    chart_data = {
        "Indikator": [
            item[0] for item in data
        ],
        "Skor": [
            item[1] for item in data
        ]
    }

    st.bar_chart(
        chart_data,
        x="Indikator",
        y="Skor",
        horizontal=True
    )

    st.caption(
        "Data merupakan simulasi untuk tugas "
        "implementasi COBIT 2019."
    )
