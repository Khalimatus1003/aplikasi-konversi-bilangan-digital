import streamlit as st

st.set_page_config(
    page_title="Konversi Bilangan Digital",
    page_icon="🔢"
)

st.title("Aplikasi Konversi Bilangan Digital")
st.write("Konversi Desimal, Biner, Oktal, dan Heksadesimal.")

jenis = {
    "Desimal": 10,
    "Biner": 2,
    "Oktal": 8,
    "Heksadesimal": 16
}

asal = st.selectbox("Pilih bilangan asal:", list(jenis.keys()))
tujuan = st.selectbox("Pilih bilangan tujuan:", list(jenis.keys()))

angka = st.text_input("Masukkan angka:")

if st.button("Konversi Sekarang"):
    try:
        nilai = int(angka.strip(), jenis[asal])

        hasil = format(
            nilai,
            {2: "b", 8: "o", 10: "d", 16: "X"}[jenis[tujuan]]
        )

        st.success("Konversi berhasil!")
        st.subheader(f"Hasil: {hasil}")

        st.write("### Hasil Semua Sistem Bilangan")
        st.write("Desimal:", format(nilai, "d"))
        st.write("Biner:", format(nilai, "b"))
        st.write("Oktal:", format(nilai, "o"))
        st.write("Heksadesimal:", format(nilai, "X"))

    except ValueError:
        st.error("Angka yang dimasukkan tidak valid!")

st.caption("Dibuat menggunakan Python dan Streamlit.")