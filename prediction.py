import pandas as pd
import joblib
import argparse

def predict_attrition():
    data_file = 'test.csv'

    try:
        # 1. Muat pipeline yang sudah dilatih
        pipeline = joblib.load('attrition_model.pkl')
    except FileNotFoundError:
        print("Error: File pipeline 'attrition_m    odel.pkl' tidak ditemukan.")
        print("Pastikan Anda sudah menjalankan notebook training dan menyimpannya.")
        return None

    try:
        # 2. Baca data baru dari file CSV
        data_baru = pd.read_csv(data_file)
    except FileNotFoundError:
        print(f"Error: File data '{data_file}' tidak ditemukan.")
        return None

    # Simpan data asli untuk ditampilkan nanti
    data_asli = data_baru.copy()

    # 3. Lakukan Prediksi
    # Pipeline akan secara otomatis mengaplikasikan encoding dan scaling
    prediksi = pipeline.predict(data_baru)
    prediksi_proba = pipeline.predict_proba(data_baru)

    # 4. Format Hasil
    data_asli['Prediksi_Attrition'] = prediksi
    data_asli['Probabilitas_Attrition(%)'] = prediksi_proba[:, 1] * 100
    data_asli['Prediksi_Attrition'] = data_asli['Prediksi_Attrition'].apply(lambda x: 'Ya' if x == 1.0 else 'Tidak')

    return data_asli[['JobRole', 'OverTime', 'MonthlyIncome', 'Prediksi_Attrition', 'Probabilitas_Attrition(%)']]


# Blok ini akan dijalankan jika script dieksekusi secara langsung
if __name__ == '__main__':

    # Panggil fungsi prediksi (tidak perlu argumen)
    hasil_prediksi = predict_attrition()

    # Tampilkan hasilnya
    if hasil_prediksi is not None:
        print("\n--- Hasil Prediksi untuk Data dari 'data_prediksi.csv' ---")
        print(hasil_prediksi.to_string())