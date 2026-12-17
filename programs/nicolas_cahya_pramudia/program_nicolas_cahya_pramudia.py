import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def tampilkan_program_nicolas_cahya_pramudia():
    """Menampilkan dashboard evaluasi COBIT 5 untuk SIAKAD UMK."""
    # ==========================================
    # KONFIGURASI HALAMAN
    # ==========================================


    st.title("Dashboard Evaluasi COBIT 5")
    st.subheader("Sistem Informasi Akademik Universitas Muria Kudus")
    st.caption("Evaluasi berdasarkan penilaian persepsi pengguna mahasiswa")

    st.divider()

    # ==========================================
    # KONFIGURASI DOMAIN DAN INDIKATOR
    # ==========================================

    kelompok_domain = {
        "DSS01": [f"DSS01_{i}" for i in range(1, 6)],
        "DSS02": [f"DSS02_{i}" for i in range(1, 6)],
        "MEA01": [f"MEA01_{i}" for i in range(1, 6)]
    }

    nama_domain = {
        "DSS01": "Manage Operations",
        "DSS02": "Manage Service Requests and Incidents",
        "MEA01": "Monitor, Evaluate and Assess Performance and Conformance"
    }

    def kategori_evaluasi(nilai):
        if pd.isna(nilai):
            return "Tidak Ada Data"
        elif nilai <= 20:
            return "Sangat Rendah"
        elif nilai <= 40:
            return "Rendah"
        elif nilai <= 60:
            return "Sedang"
        elif nilai <= 80:
            return "Tinggi"
        else:
            return "Sangat Tinggi"


    def rekomendasi_domain(domain, indeks):
        if pd.isna(indeks):
            return "Data belum mencukupi untuk menyusun rekomendasi."

        if domain == "DSS01":
            if indeks <= 60:
                return "Perlu meningkatkan kestabilan akses, operasional, dan fungsi layanan SIAKAD."
            elif indeks <= 80:
                return "Perlu meningkatkan pemantauan operasional dan mengurangi gangguan sistem."
            return "Pertahankan kestabilan operasional dan lakukan evaluasi secara berkala."

        elif domain == "DSS02":
            if indeks <= 60:
                return "Perlu memperjelas saluran pengaduan dan meningkatkan respons terhadap kendala pengguna."
            elif indeks <= 80:
                return "Perlu meningkatkan kecepatan penanganan keluhan dan informasi penyelesaian masalah."
            return "Pertahankan kualitas penanganan keluhan dan tingkatkan konsistensi layanan bantuan."

        elif domain == "MEA01":
            if indeks <= 60:
                return "Perlu meningkatkan penyampaian informasi gangguan, pembaruan, dan kinerja layanan."
            elif indeks <= 80:
                return "Perlu meningkatkan keterbukaan informasi dan pemantauan kualitas layanan."
            return "Pertahankan transparansi informasi dan evaluasi kinerja layanan secara berkala."


    # ==========================================
    # SIDEBAR
    # ==========================================

    st.sidebar.title("Menu Dashboard")
    st.sidebar.info(
        "Unggah data kuesioner dalam format CSV "
        "untuk memulai proses evaluasi."
    )

    file_csv = st.sidebar.file_uploader(
        "Upload Dataset Kuesioner",
        type=["csv"]
    )

    st.sidebar.caption(
        "Kolom yang dibutuhkan: Responden, Semester, "
        "Frekuensi_Penggunaan, serta 15 indikator COBIT 5."
    )

    # ==========================================
    # PROSES DATA
    # ==========================================

    if file_csv is None:
        st.info("Silakan unggah file dataset kuesioner CSV melalui menu di sebelah kiri.")

        st.markdown("### Proses evaluasi yang tersedia")

        col1, col2, col3 = st.columns(3)

        col1.metric("DSS01", "Operasional")
        col2.metric("DSS02", "Penanganan Keluhan")
        col3.metric("MEA01", "Evaluasi Kinerja")

        st.markdown("### Skala Penilaian")
        st.write(
            "1 = Sangat Tidak Setuju | "
            "2 = Tidak Setuju | "
            "3 = Netral | "
            "4 = Setuju | "
            "5 = Sangat Setuju"
        )

        st.caption(
            "Gunakan dataset simulasi untuk pengujian aplikasi. "
            "Hasil penelitian akhir harus menggunakan data kuesioner sebenarnya."
        )

    else:
        try:
            df = pd.read_csv(file_csv)

            # Memeriksa kelengkapan kolom
            kolom_wajib = [
                "Responden",
                "Semester",
                "Frekuensi_Penggunaan"
            ]

            for kolom in kelompok_domain.values():
                kolom_wajib.extend(kolom)

            kolom_hilang = [
                kolom for kolom in kolom_wajib
                if kolom not in df.columns
            ]

            if kolom_hilang:
                st.error(
                    "Dataset belum lengkap. Kolom yang tidak ditemukan: "
                    + ", ".join(kolom_hilang)
                )
                st.stop()

            # Validasi nilai indikator
            semua_indikator = [
                item
                for daftar in kelompok_domain.values()
                for item in daftar
            ]

            for kolom in semua_indikator:
                df[kolom] = pd.to_numeric(
                    df[kolom], errors="coerce"
                )

                nilai_tidak_valid = (
                    df[kolom].notna()
                    & ~df[kolom].isin([1, 2, 3, 4, 5])
                )

                if nilai_tidak_valid.any():
                    st.error(
                        f"Kolom {kolom} memiliki nilai di luar skala 1–5."
                    )
                    st.stop()

            # Menghitung hasil domain
            hasil = []

            for domain, kolom in kelompok_domain.items():
                rata_rata = df[kolom].mean().mean()

                if pd.isna(rata_rata):
                    indeks = np.nan
                else:
                    indeks = ((rata_rata - 1) / 4) * 100

                hasil.append({
                    "Domain": domain,
                    "Nama Proses": nama_domain[domain],
                    "Rata-Rata": rata_rata,
                    "Indeks": indeks,
                    "Kategori": kategori_evaluasi(indeks),
                    "Rekomendasi": rekomendasi_domain(domain, indeks)
                })

            hasil_domain = pd.DataFrame(hasil)

            # ======================================
            # DASHBOARD RINGKASAN
            # ======================================

            st.success("Dataset berhasil dibaca dan divalidasi.")

            st.header("Ringkasan Evaluasi")

            jumlah_responden = len(df)
            jumlah_domain = len(hasil_domain)
            indeks_keseluruhan = hasil_domain["Indeks"].mean()

            c1, c2, c3 = st.columns(3)

            c1.metric("Jumlah Responden", jumlah_responden)
            c2.metric("Jumlah Proses", jumlah_domain)

            if pd.notna(indeks_keseluruhan):
                c3.metric(
                    "Indeks Keseluruhan",
                    f"{indeks_keseluruhan:.2f}"
                )
            else:
                c3.metric("Indeks Keseluruhan", "Belum tersedia")

            st.divider()

            # ======================================
            # HASIL EVALUASI DOMAIN
            # ======================================

            st.header("Hasil Evaluasi Setiap Proses")

            st.dataframe(
                hasil_domain,
                use_container_width=True,
                hide_index=True
            )

            # ======================================
            # GRAFIK
            # ======================================

            st.header("Grafik Perbandingan Proses COBIT 5")

            fig, ax = plt.subplots(figsize=(10, 5))

            nilai_grafik = hasil_domain["Indeks"].fillna(0)

            ax.bar(
                hasil_domain["Domain"],
                nilai_grafik
            )

            ax.set_title("Indeks Evaluasi COBIT 5 pada SIAKAD UMK")
            ax.set_xlabel("Proses COBIT 5")
            ax.set_ylabel("Indeks Evaluasi (0–100)")
            ax.set_ylim(0, 100)
            ax.grid(axis="y", linestyle="--", alpha=0.4)

            for i, nilai in enumerate(hasil_domain["Indeks"]):
                if pd.notna(nilai):
                    ax.text(
                        i, nilai + 2,
                        f"{nilai:.2f}",
                        ha="center"
                    )

            st.pyplot(fig)
            plt.close(fig)

            # ======================================
            # DETAIL INDIKATOR
            # ======================================

            st.header("Analisis Setiap Indikator")

            hasil_indikator = []

            for domain, kolom in kelompok_domain.items():
                for item in kolom:
                    hasil_indikator.append({
                        "Domain": domain,
                        "Indikator": item,
                        "Jumlah Jawaban": df[item].count(),
                        "Rata-Rata": df[item].mean()
                    })

            tabel_indikator = pd.DataFrame(hasil_indikator)

            st.dataframe(
                tabel_indikator.round(2),
                use_container_width=True,
                hide_index=True
            )

            # ======================================
            # REKOMENDASI
            # ======================================

            st.header("Rekomendasi Perbaikan")

            for _, baris in hasil_domain.iterrows():
                with st.expander(
                    f"{baris['Domain']} - {baris['Nama Proses']}"
                ):
                    st.write(
                        "**Indeks:**",
                        "Belum tersedia"
                        if pd.isna(baris["Indeks"])
                        else f"{baris['Indeks']:.2f}"
                    )
                    st.write("**Kategori:**", baris["Kategori"])
                    st.write("**Rekomendasi:**", baris["Rekomendasi"])

            # ======================================
            # DATA RESPONDEN
            # ======================================

            st.header("Data Responden")

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

            # ======================================
            # DOWNLOAD HASIL
            # ======================================

            st.header("Unduh Hasil Evaluasi")

            csv_hasil = hasil_domain.to_csv(
                index=False
            ).encode("utf-8-sig")

            st.download_button(
                label="Download Hasil Evaluasi CSV",
                data=csv_hasil,
                file_name="hasil_evaluasi_cobit5_umk.csv",
                mime="text/csv"
            )

            csv_indikator = tabel_indikator.to_csv(
                index=False
            ).encode("utf-8-sig")

            st.download_button(
                label="Download Hasil Indikator CSV",
                data=csv_indikator,
                file_name="hasil_indikator_cobit5_umk.csv",
                mime="text/csv"
            )

            st.caption(
                "Catatan: hasil merupakan indeks evaluasi persepsi pengguna, "
                "bukan Capability Level resmi COBIT 5."
            )

        except Exception as e:
            st.error(f"Terjadi kesalahan saat memproses data: {e}")
