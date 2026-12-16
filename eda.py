# Import Libraries

import streamlit as st
import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns

# buat fungsi untuk halaman EDA
def run():
    # judul app
    st.title('Tokyo Apartment Rent Prediction')
    # deskripsi app
    st.write('''
    Aplikasi ini membantu calon penyewa memperkirakan harga sewa bulanan apartemen di Tokyo 
    berdasarkan karakteristik dan lokasi apartemen.
    ''')

    # load dataset
    data = pd.read_csv(Path(__file__).parent / 'tokyo_apartment.csv')

    # Filter jenis properti apartemen
    df = data[data['Property_Type'] == 'Apartment'].copy()

    # menampilkan dataset
    st.write('## Dataset Apartemen di Tokyo')
    st.dataframe(df)

    # visualisasi distribusi harga sewa (EDA 1)
    st.write('## 1. Distribusi Harga Sewa Apartemen di Tokyo')

    fig = plt.figure(figsize=(10, 5))
    sns.histplot(data=df, x='Monthly_Rent_JPY', bins=50, kde=True)

    # menambahkan garis mean dan median
    plt.axvline(df['Monthly_Rent_JPY'].mean(), color='red', linestyle='--', label='Mean')
    plt.axvline(df['Monthly_Rent_JPY'].median(), color='green', linestyle='--', label='Median')

    plt.title('Harga Sewa Bulanan (JPY)')
    plt.ylabel('Jumlah Apartemen')
    plt.ticklabel_format(style='plain', axis='x')
    plt.legend()

    # tampilin grafik di streamlit
    st.pyplot(fig)
    plt.close(fig)

    st.write('''
    Distribusi harga sewa sangat miring ke kanan dengan median sebesar 155.000 yen per bulan.
    Sebagian kecil apartemen memiliki harga sewa yang sangat tinggi.
    ''')

    # Visualisasi hubungan luas apartemen dengan harga sewa (EDA 2)
    st.write('## 2. Hubungan Luas Apartemen dengan Harga Sewa Berdasarkan Layout')

    fig = plt.figure(figsize=(8, 6))

    sns.scatterplot(data=df, x='Size_sqm', y='Monthly_Rent_JPY',
                hue='Layout', palette= 'tab20', alpha=0.6)
    plt.title('Hubungan Luas Apartemen dengan Harga Sewa Berdasarkan layout')
    plt.xlabel('Luas Apartemen (m²)')
    plt.ylabel('Harga Sewa Bulanan (JPY)')
    plt.ticklabel_format(style='plain', axis='y')
    plt.legend(bbox_to_anchor=(1.02, 1), loc='upper left')

    st.pyplot(fig)
    plt.close(fig)

    st.write('''
    Semakin luas apartemen, harga sewanya cenderung akan semakin mahal.
    ''')

    # Visualisasi harga sewa berdasarkan wilayan (EDA 3)
    st.write('## 3. Hubungan Lokasi dengan Harga Sewa Apartemen')

    sewa_wilayah = df.groupby('Ward')['Monthly_Rent_JPY'].median()

    sewa_plot = sewa_wilayah.sort_values(ascending=False)

    fig = plt.figure(figsize=(10, 10))
    sns.barplot(x=sewa_plot.values, y=sewa_plot.index, color='steelblue')

    plt.xlabel('Median Harga Sewa Bulanan (JPY)')
    plt.ylabel('Wilayah')

    st.pyplot(fig)
    plt.close(fig)

    st.write('''
    Chuo-ku memiliki median harga sewa tertinggi, sedangkan median harga sewa terendah dimiliki oleh Kokubunji
    ''')

if __name__ == '__main__':
    run()