import streamlit as st
import pandas as pd
import joblib
from pathlib import Path
import gdown
import hashlib

# load model dari Google Drive
@st.cache_resource
def load_model():
    file_id = '1q2wgk1cDtialbb65-1ffJ-bfLx2w0WY9'
    file_path = Path(__file__).parent / 'model.pkl'

    # download kalo model belum tersedia
    if not file_path.exists():
        gdown.download(id=file_id, output=str(file_path), quiet=False)

    hash_asli = 'b1fe9610e2e6ea1c23e6407b32869fca9f3bace3211d7e265c6c96139a11eb0b'
    if hashlib.sha256(file_path.read_bytes()).hexdigest() !=hash_asli:
        raise ValueError('File model tidak sesuai')

    return joblib.load(file_path)

model = load_model()

def run():
    st.title('Prediksi Harga Sewa Apartemen di Tokyo')
    st.write('Masukkan karakteristik apartemen untuk mendapatkan estimasi harga sewa bulanan dalam satuan yen (JPY)')

    # load dataset
    data = pd.read_csv(Path(__file__).parent / 'tokyo_apartment.csv')
    df = data[data['Property_Type'] == 'Apartment'].copy()

    # buat form input
    with st.form('form_apartemen'):

        # input fitur kategorikal
        layout = st.selectbox('Layout Apartemen', sorted(df['Layout'].unique()))
        ward = st.selectbox('Wilayah', sorted(df['Ward'].unique()))

        # input fitur numerik
        walk = st.number_input('Waktu Berjalan ke Stasiun (menit)', min_value=1, value=7)
        size = st.number_input('Luas Apartemen (m²)', min_value=1.0, value=25.0)
        floor = st.number_input('Lantai Apartemen', min_value=1, value=3)
        total_floors = st.number_input('Total Lantai Bangunan', min_value=1, value=8)

        submit = st.form_submit_button('Prediksi Harga Sewa')
    if submit:
        if floor > total_floors:
            st.error('Lantai apartemen tidak boleh melebihi total lantai bangunan')
            return

        data_inf = pd.DataFrame({
            'Layout': [layout],
            'Ward': [ward],
            'Walk_to_Station_mins': [walk],
            'Size_sqm': [size],
            'Floor': [floor],
            'Total_Floors': [total_floors]
        })

        st.write('## Data Apartemen')
        st.dataframe(data_inf)

        # melakukan prediksi
        prediksi = model.predict(data_inf)

        # menampilkan prediksi
        st.write('## Prediksi Harga Sewa:', int(prediksi[0]), 'JPY/bulan')

if __name__ == '__main__':
    run()