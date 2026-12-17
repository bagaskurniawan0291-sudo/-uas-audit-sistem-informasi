
import pandas as pd
import streamlit as st


# ==================================================
# DATA AUDIT COBIT 5 - BENGKEL MOTOR
# Sumber: Program Muhammad Rifky Prayoga
# ==================================================

DATA = [
    ("APO", "APO01", "Manage the IT Management Framework", 1, 3,
     "Tidak ada form dan prosedur baku; pencatatan memakai nota dan buku manual",
     "Susun SOP dan form baku pencatatan servis serta pengambilan part"),

    ("APO", "APO10", "Manage Suppliers", 1, 3,
     "Pembelian part berdasarkan perkiraan atau ingatan, bukan kebutuhan servis",
     "Buat prosedur pembelian berdasarkan stok minimum dan riwayat pemakaian"),

    ("APO", "APO12", "Manage Risk", 1, 3,
     "Part rawan hilang atau terpakai tanpa tercatat; selisih stok tidak dianalisis",
     "Identifikasi risiko kehilangan part dan tetapkan pemeriksaan selisih stok"),

    ("BAI", "BAI08", "Manage Knowledge", 1, 3,
     "Riwayat servis dan garansi part tidak tersimpan sistematis",
     "Dokumentasikan riwayat servis kendaraan dan garansi part"),

    ("BAI", "BAI09", "Manage Assets", 1, 3,
     "Stok dicatat manual dan terpisah; angka berbeda dengan kondisi fisik",
     "Lakukan stok opname berkala dan rekonsiliasi stok dengan nota"),

    ("DSS", "DSS01", "Manage Operations", 2, 3,
     "Servis berjalan rutin, tetapi nota kerja ditulis tangan",
     "Standarkan nota kerja dan alur pelaksanaan servis"),

    ("DSS", "DSS02", "Manage Service Requests and Incidents", 2, 3,
     "Komplain pelanggan ditangani informal tanpa pencatatan",
     "Catat komplain pelanggan dan tindak lanjutnya"),

    ("DSS", "DSS06", "Manage Business Process Controls", 1, 3,
     "Pemakaian part tidak tertaut ke kendaraan, pelanggan, dan mekanik",
     "Wajibkan setiap pengeluaran part tercatat per kendaraan, pelanggan, dan mekanik"),

    ("MEA", "MEA01", "Monitor, Evaluate and Assess Performance and Conformance", 1, 3,
     "Laporan dibuat manual dari banyak sumber, lambat, dan rawan salah",
     "Susun laporan bulanan dengan format tetap dan penanggung jawab jelas"),

    ("MEA", "MEA02", "Monitor, Evaluate and Assess the System of Internal Control", 1, 3,
     "Tidak ada pemeriksaan stok dan tagihan secara berkala",
     "Jadwalkan pemeriksaan stok dan kesesuaian tagihan secara berkala"),
]


LEVEL = {
    0: "Incomplete",
    1: "Performed",
    2: "Managed",
    3: "Established",
    4: "Predictable",
    5: "Optimising"
}


DOMAIN_NAME = {
    "APO": "Align, Plan and Organise",
    "BAI": "Build, Acquire and Implement",
    "DSS": "Deliver, Service and Support",
    "MEA": "Monitor, Evaluate and Assess",
}


# ==================================================
# FUNGSI UTAMA PROGRAM RIFKY
# ==================================================

def tampilkan_program_muhammad_rifky_prayoga():

    df_awal = pd.DataFrame(
        DATA,
        columns=[
            "Domain",
            "Kode",
            "Nama Proses",
            "Level Saat Ini",
            "Level Target",
            "Dasar Temuan",
            "Rekomendasi"
        ]
    )

    # HEADER
    st.title("🔧 Dasbor Audit Tata Kelola TI - Bengkel Motor")

    st.caption(
        "Kerangka kerja COBIT 5 | "
        "Mata Kuliah Audit Sistem Informasi | "
        "Tugas 2 Ganjil 2026"
    )

    # ==================================================
    # SIDEBAR
    # ==================================================

    with st.sidebar:

        st.header("Pengaturan Audit Rifky")

        domain_pilihan = st.selectbox(
            "Pilih domain",
            ["Semua"] + list(DOMAIN_NAME.keys()),
            format_func=lambda d: (
                d if d == "Semua"
                else f"{d} - {DOMAIN_NAME[d]}"
            ),
            key="rifky_domain"
        )

        st.markdown("---")

        st.subheader("Ubah level saat ini")

        st.caption(
            "Geser nilai untuk simulasi hasil audit. "
            "Gap dan grafik ikut berubah."
        )

        df = df_awal.copy()

        for i, row in df_awal.iterrows():

            df.loc[i, "Level Saat Ini"] = st.slider(
                row["Kode"],
                0,
                5,
                int(row["Level Saat Ini"]),
                key=f"rifky_{row['Kode']}"
            )

        st.markdown("---")

        st.caption(
            "Skor awal adalah penilaian simulasi berdasarkan "
            "temuan kondisi bengkel, bukan hasil wawancara langsung."
        )

    # ==================================================
    # PERHITUNGAN GAP
    # ==================================================

    df["GAP"] = (
        df["Level Target"] - df["Level Saat Ini"]
    ).clip(lower=0)

    if domain_pilihan == "Semua":
        tampil = df.copy()
    else:
        tampil = df[df["Domain"] == domain_pilihan].copy()

    # ==================================================
    # METRIK AUDIT
    # ==================================================

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Jumlah proses",
        len(tampil)
    )

    c2.metric(
        "Rata-rata current",
        f"{tampil['Level Saat Ini'].mean():.2f}"
    )

    c3.metric(
        "Rata-rata target",
        f"{tampil['Level Target'].mean():.2f}"
    )

    c4.metric(
        "Rata-rata gap",
        f"{tampil['GAP'].mean():.2f}"
    )

    # ==================================================
    # TAB MENU
    # ==================================================

    tab1, tab2, tab3 = st.tabs([
        "Tabel proses",
        "Grafik",
        "Rekomendasi"
    ])

    # ==================================================
    # TAB 1 - TABEL PROSES
    # ==================================================

    with tab1:

        st.subheader("Hasil Penilaian Proses COBIT 5")

        t = tampil[
            [
                "Domain",
                "Kode",
                "Nama Proses",
                "Level Saat Ini",
                "Level Target",
                "GAP",
                "Dasar Temuan"
            ]
        ].copy()

        t.insert(
            4,
            "Status",
            t["Level Saat Ini"].map(LEVEL)
        )

        st.dataframe(
            t,
            width="stretch",
            hide_index=True
        )

        st.download_button(
            "Unduh data (CSV)",
            t.to_csv(index=False).encode("utf-8-sig"),
            "hasil_audit_cobit5_rifky.csv",
            "text/csv",
            key="rifky_download"
        )

    # ==================================================
    # TAB 2 - GRAFIK
    # ==================================================

    with tab2:

        ring = (
            df.groupby("Domain")[
                ["Level Saat Ini", "Level Target", "GAP"]
            ]
            .mean()
            .round(2)
        )

        st.subheader("Current vs Target per Domain")

        st.bar_chart(
            ring[["Level Saat Ini", "Level Target"]]
        )

        st.subheader(
            "Gap per Proses"
            + (
                ""
                if domain_pilihan == "Semua"
                else f" (Domain {domain_pilihan})"
            )
        )

        st.bar_chart(
            tampil.set_index("Kode")["GAP"]
        )

        st.subheader("Ringkasan Domain")

        st.dataframe(
            ring,
            width="stretch"
        )

        st.info(
            f"Rata-rata kapabilitas total: "
            f"**{df['Level Saat Ini'].mean():.2f}** "
            f"dari target "
            f"**{df['Level Target'].mean():.2f}**"
        )

    # ==================================================
    # TAB 3 - REKOMENDASI
    # ==================================================

    with tab3:

        st.subheader("Rekomendasi Perbaikan Audit")

        prioritas = tampil[
            tampil["GAP"] > 0
        ].sort_values(
            ["GAP", "Kode"],
            ascending=[False, True]
        )

        if prioritas.empty:

            st.success(
                "Semua proses sudah mencapai target."
            )

        for _, r in prioritas.iterrows():

            with st.expander(
                f"{r['Kode']} - {r['Nama Proses']} "
                f"(Gap {int(r['GAP'])})"
            ):

                st.write(
                    f"**Temuan:** {r['Dasar Temuan']}"
                )

                st.write(
                    f"**Rekomendasi:** {r['Rekomendasi']}"
                )
