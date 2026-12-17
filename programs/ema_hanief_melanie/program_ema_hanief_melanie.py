
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


def tampilkan_program_ema_hanief_melanie():

    st.title("💄 Evaluasi COBIT 2019")
    st.subheader(
        "Sistem Informasi Penjualan Kosmetik Berbasis Web"
    )

    st.write(
        "Aplikasi ini digunakan untuk menampilkan hasil "
        "evaluasi tata kelola teknologi informasi "
        "menggunakan framework COBIT 2019."
    )

    st.divider()

    # DATA PENILAIAN ASLI
    data_cobit = {
        "Domain": ["EDM01", "EDM02", "EDM03"],
        "Komponen": [
            "Evaluate Governance System",
            "Direct Governance System",
            "Monitor Governance System"
        ],
        "Nilai": [3, 3, 2]
    }

    df = pd.DataFrame(data_cobit)

    # PERHITUNGAN
    total_nilai = df["Nilai"].sum()
    jumlah_domain = len(df)
    rata_rata = total_nilai / jumlah_domain
    persentase = (rata_rata / 5) * 100

    if persentase >= 80:
        kategori = "Sangat Baik"
    elif persentase >= 60:
        kategori = "Baik"
    elif persentase >= 40:
        kategori = "Cukup"
    else:
        kategori = "Kurang"

    # REKOMENDASI
    rekomendasi = {
        "EDM01": (
            "Meningkatkan evaluasi sistem tata kelola TI "
            "dan memastikan kebijakan diterapkan dengan baik."
        ),
        "EDM02": (
            "Meningkatkan pengarahan dan pengawasan agar "
            "sistem informasi penjualan memberikan manfaat optimal."
        ),
        "EDM03": (
            "Meningkatkan pemantauan risiko TI, keamanan "
            "data pelanggan, dan keamanan transaksi penjualan."
        )
    }

    df_hasil = df.copy()
    df_hasil["Rekomendasi"] = df_hasil["Domain"].map(rekomendasi)
    df_hasil["Rata-rata"] = round(rata_rata, 2)
    df_hasil["Persentase"] = round(persentase, 2)
    df_hasil["Kategori"] = kategori

    # RINGKASAN
    st.subheader("Ringkasan Hasil Evaluasi")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Nilai", total_nilai)
    col2.metric("Jumlah Domain", jumlah_domain)
    col3.metric("Rata-rata", round(rata_rata, 2))
    col4.metric("Persentase", f"{persentase:.2f}%")

    st.info(f"Kategori Penilaian: **{kategori}**")

    st.divider()

    # TABEL PENILAIAN
    st.subheader("Tabel Penilaian COBIT 2019")
    st.dataframe(df, use_container_width=True, hide_index=True)

    # GRAFIK
    st.subheader("Grafik Hasil Evaluasi COBIT 2019")

    fig, ax = plt.subplots(figsize=(8, 4))

    ax.bar(df["Domain"], df["Nilai"])
    ax.set_title("Grafik Hasil Evaluasi COBIT 2019")
    ax.set_xlabel("Domain COBIT")
    ax.set_ylabel("Nilai Evaluasi")
    ax.set_ylim(0, 5)
    ax.grid(axis="y", linestyle="--", alpha=0.5)

    st.pyplot(fig)
    plt.close(fig)

    st.divider()

    # REKOMENDASI
    st.subheader("Rekomendasi Per Domain")

    for _, baris in df.iterrows():
        domain = baris["Domain"]

        with st.expander(f"{domain} - Nilai {baris['Nilai']}"):
            st.write(rekomendasi[domain])

    # TABEL HASIL AKHIR
    st.subheader("Hasil Evaluasi Lengkap")

    st.dataframe(
        df_hasil,
        use_container_width=True,
        hide_index=True
    )

    # DOWNLOAD CSV
    csv = df_hasil.to_csv(index=False).encode("utf-8-sig")

    st.download_button(
        label="📥 Download Hasil Evaluasi CSV",
        data=csv,
        file_name="hasil_evaluasi_cobit_kosmetik.csv",
        mime="text/csv"
    )

    st.divider()

    # KESIMPULAN
    st.subheader("Kesimpulan")

    st.write(
        f"Hasil evaluasi menunjukkan kategori {kategori} "
        f"dengan persentase {persentase:.2f}%."
    )

    st.write(
        "Perlu dilakukan peningkatan tata kelola dan "
        "pemantauan risiko teknologi informasi."
    )
