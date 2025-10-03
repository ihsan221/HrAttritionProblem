# Proyek Pertama: Menyelesaikan Permasalahan Perusahaan Jaya Jaya Maju

## Business Understanding

Perusahaan Jaya Jaya Maju ini sedang mengalami pertumbuhan pesat, namun diiringi dengan tingkat employee attrition yang cukup tinggi. Kehilangan karyawan, terutama yang berkinerja baik, menyebabkan kerugian baik dari segi biaya rekrutmen maupun hilangnya pengetahuan institusional. Perusahaan perlu memahami faktor-faktor utama yang menyebabkan karyawan mengundurkan diri dan membangun sistem untuk mengidentifikasi karyawan yang berisiko secara proaktif.

### Permasalahan Bisnis

Tingginya tingkat attrition dapat mengindikasikan ketidakpuasan karyawan, ketidakcocokan budaya kerja, atau penawaran gaji dan tunjangan yang kurang kompetitif. Gaji yang tidak kompetitif bisa menjadi alasan utama karyawan meninggalkan perusahaan, terutama jika gaji mereka tidak sesuai dengan beban kerja atau tanggung jawab. Permasalahan terkait jarak dari rumah ke kantor juga memeiliki hubungan dengan tinngginya attrition rate tersebut. Berikut adalah pertanyaan bisnis yang dapat diuraikan lebih lanjut:

1. Tingkat Attrition Tinggi: Perusahaan ingin menekan angka attrition untuk menjaga stabilitas tim dan efisiensi operasional.
2. Ketidaktahuan Faktor Pendorong: Manajemen belum mengetahui secara pasti apa saja faktor utama yang membuat karyawan merasa tidak betah dan memutuskan untuk keluar.
3. Tidak Adanya Peringatan Dini: Tim HR tidak memiliki alat untuk mendeteksi karyawan yang berpotensi akan mengundurkan diri, sehingga sulit untuk melakukan intervensi sebelum terlambat.

### Cakupan Proyek

1. Melakukan analisis data eksplorasi (Exploratory Data Analysis) untuk menemukan pola dan faktor yang berkorelasi dengan attrition.
2. Membangun, melatih, dan mengevaluasi model klasifikasi machine learning untuk memprediksi attrition.
3. Membuat dasbor interaktif untuk memvisualisasikan data attrition dan memudahkan pemantauan oleh tim manajemen atau HR.
4. Memberikan rekomendasi bisnis yang dapat ditindaklanjuti berdasarkan temuan dari data.

### Persiapan

Sumber data: <a href="https://github.com/dicodingacademy/dicoding_dataset/tree/main/employee">Dataset Employee Jaya Jaya Maju</a>

Setup environment:

- Buka terminal atau command prompt, lalu masukan perintah dibawah ini

```
conda create --name mlops-attrition python=3.9.15
```

- Aktifkan environment yang baru dibuat

```
conda activate mlops-attrition
```

- Download semua dependencies yang berada di file requirements.txt

```
pip install -r requirements.txt
```

- Buat kernel baru bernama 'mlops attrition' di jupyter

```
python -m ipykernel install --user --name mlops-attrition --display-name "mlops attrition"
```
- Setelah semua selesai, buka Jupyter Notebook

```
jupyter notebook
```

## Business Dashboard

![Gambaran Umum Dashboard Attrition](ihsanferniansyah_021-dashboard.png) 

Berdasarkan analisis dari dashboard yang telah dibuat, ditemukan beberapa wawasan penting mengenai attrition karyawan di Perusahaan Jaya Jaya Maju:

- Tingkat Attrition Secara Keseluruhan: Dari total 1.058 karyawan, sebanyak 179 karyawan (sekitar 16.9%) telah mengundurkan diri (attrition), sementara 879 karyawan (sekitar 83.1%) masih bertahan. Angka 16.9% ini tergolong cukup tinggi dan memerlukan perhatian serius.

- Attrition per Departemen: Departemen Research & Development (R&D) menjadi penyumbang terbesar angka attrition dengan porsi 59.8%, diikuti oleh departemen Sales sebesar 36.9%. Ini mengindikasikan adanya masalah spesifik yang mungkin terjadi di kedua departemen tersebut.

- Pengaruh Lembur (Overtime): Faktor lembur memiliki korelasi kuat dengan attrition. Dari 179 karyawan yang keluar, 54.7% di antaranya adalah karyawan yang bekerja lembur. Hal ini menunjukkan bahwa beban kerja berlebih atau kompensasi lembur yang tidak sepadan dapat menjadi pemicu utama karyawan untuk resign.

- Pengaruh Usia: Attrition tertinggi terjadi pada kelompok usia produktif, yaitu 30 - 37.5 tahun (59 karyawan) dan 22.5 - 30 tahun (47 karyawan). Karyawan di rentang usia ini kemungkinan besar sedang mencari jenjang karier yang lebih baik dan stabilitas jangka panjang.

- Pengaruh Masa Kerja: Karyawan baru atau yang memiliki masa kerja singkat adalah kelompok yang paling rentan. Sebanyak 106 karyawan yang resign memiliki masa kerja 0 - 5 tahun. Angka ini menurun drastis seiring dengan bertambahnya masa kerja, menandakan bahwa karyawan yang lebih loyal cenderung bertahan lebih lama.

- Pengaruh Promosi: Mayoritas karyawan yang attrition (122 orang) terakhir kali menerima promosi dalam rentang waktu 0 - 2 tahun. Hal ini bisa mengindikasikan bahwa promosi tidak cukup untuk mempertahankan karyawan, atau ekspektasi setelah promosi tidak terpenuhi.

- Pengaruh Keseimbangan Kehidupan Kerja (Work-Life Balance): Sebagian besar karyawan yang keluar memiliki skor Work-Life Balance di angka 3 (dari skala yang kemungkinan 1-4). Walaupun skor ini terlihat baik, jumlah absolut yang tinggi menunjukkan bahwa persepsi "cukup seimbang" mungkin belum memadai untuk mencegah mereka mencari peluang di tempat lain.

Akses Dashboard
Untuk dapat melihat dan berinteraksi dengan dashboard secara langsung, reviewer dapat menggunakan kredensial berikut:
```
Username: ferniansyahi@gmail.com
```
```
Password: ihsan123
```


## Conclusion
Berdasarkan analisis data, dapat disimpulkan bahwa attrition di Perusahaan Jaya Jaya Maju didorong oleh beberapa faktor utama. Karyawan yang paling berisiko untuk mengundurkan diri adalah mereka yang:

- Bekerja di departemen Research & Development atau Sales.
- Sering mengambil waktu lembur. 
- Berada pada kelompok usia produktif (22.5 - 37.5 tahun). 
- Memiliki masa kerja kurang dari 5 tahun.

Faktor-faktor ini saling terkait dan menunjukkan adanya masalah pada manajemen beban kerja, pengembangan karier untuk karyawan di tahap awal, dan strategi retensi di departemen-departemen kunci.

### Rekomendasi Action Items 
1. Evaluasi Beban Kerja dan Lembur: Lakukan audit beban kerja di departemen R&D dan Sales untuk mengurangi ketergantungan pada lembur dan mencegah burnout. 
2. Perkuat Program Retensi Karyawan Baru: Buat program mentoring dan jalur karier yang jelas untuk meningkatkan loyalitas karyawan dengan masa kerja kurang dari 5 tahun. 
3. Gali Akar Masalah per Departemen: Adakan survei atau diskusi terfokus (FGD) di departemen R&D dan Sales untuk memahami dan mengatasi tantangan spesifik yang mereka hadapi. 
4. Tinjau Ulang Paket Kompensasi: Pastikan paket kompensasi dan tunjangan, terutama setelah promosi, sudah kompetitif dan sesuai dengan tanggung jawab baru untuk meningkatkan kepuasan karyawan.