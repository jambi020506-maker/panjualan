import streamlit as st
import pandas as pd

st.title("Sistem CRUD Penjualan Barang")

if "data_penjualan" not in st.session_state:
    st.session_state.data_penjualan = []

st.subheader("Tambah Data")

id_penjualan = st.text_input("ID Penjualan")
nama_barang = st.text_input("Nama Barang")
jenis_barang = st.text_input("Jenis Barang")
harga = st.number_input("Harga", min_value=0)
jumlah = st.number_input("Jumlah", min_value=1)

if st.button("Simpan"):
    total = harga * jumlah
    diskon = total * 0.10 
    total_bayar = total - diskon

    st.session_state.data_penjualan.append({
        "ID": id_penjualan,
        "BARANG": nama_barang,
        "JENIS_BARANG": jenis_barang,
        "HARGA": harga,
        "JUMLAH": jumlah,
        "TOTAL": total,
        "DISKON 10%": diskon,
        "TOTAL BAYAR": total_bayar
    })

    st.success("Data berhasil disimpan!")

if len(st.session_state.data_penjualan) > 0:
    df = pd.DataFrame(st.session_state.data_penjualan)

    st.subheader("Data Penjualan")
    st.dataframe(df)

    if st.button("Hapus Semua Data"):
        st.session_state.data_penjualan = []
        st.success("Semua data berhasil dihapus!")
        st.rerun()
        