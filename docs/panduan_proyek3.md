# Kutipan panduan Proyek Akhir Visi Komputer (KEB1412 2026/2027)

Teks diambil apa adanya dari PDF panduan dosen.

## Ketentuan umum

```text
Ketentuan umum
Setiap kelompok menyelesaikan tepat tiga skenario eksperimen wajib dan lima pertanyaan anali-
sis. Tidak diperlukan pencarian hiperparameter yang luas atau perbandingan banyak arsitektur.
Gunakan Python, OpenCV/scikit-image, dan TensorFlow/Keras atau PyTorch. Dataset publik
digunakan sesuai lisensi; ukuran subset merupakan usulan yang harus diperiksa pada minggu
pertama.
```

## Proyek 3

```text
Proyek 3. Pengaruh kompresi citra terhadap klasifikasi penyakit
tanaman menggunakan CNN
Dataset: PlantVillage; target 900 citra tomat dari kelas sehat, early blight, dan late blight.
Kesesuaian data: Label kelas mendukung klasifikasi; latar relatif terkendali cocok untuk eksper-
imen kompresi, tetapi membatasi generalisasi lapangan.
Tujuan: Mengukur trade-off antara kualitas citra, ukuran penyimpanan dan performa CNN.
CLO: 1, 3, 4, 5.
Metode: JPEG, compression ratio, PSNR, SSIM, CNN dasar.
Eksperimen wajib
E1
Citra uji referensi tanpa kompresi tambahan.
E2
Citra uji JPEG quality 70.
E3
Citra uji JPEG quality 20.
Prosedur: Latih CNN satu kali pada citra asli. Gunakan citra uji berpasangan dengan dimensi
sama; simpan referensi hasil decode sebagai PNG dan gunakan encoder JPEG yang sama. Ukur
rasio ukuran PNG referensi terhadap JPEG. Jangan menyatakan citra sumber bebas kompresi
sebelumnya.
Evaluasi: Ukuran file, compression ratio, PSNR, SSIM, accuracy, macro-F1.
PSNR referensi
identik dapat bernilai tak hingga.
Pertanyaan analisis (wajib dijawab berdasarkan bukti eksperimen)
1. Bagaimana kompresi memengaruhi ukuran file dan detail gejala penyakit?
2. Bagaimana kualitas JPEG memengaruhi PSNR dan SSIM?
3. Bagaimana perubahan kualitas citra memengaruhi performa CNN?
4. Apakah kualitas visual yang lebih rendah selalu menurunkan performa klasifikasi? Tunjukkan
bukti.
5. Tingkat kualitas JPEG mana yang memberikan kompromi terbaik pada kondisi yang diuji?
Luaran khusus: Grafik kualitas JPEG versus ukuran file, PSNR/SSIM dan macro-F1; contoh
artefak kompresi.
4

```

## Aturan umum lainnya (ringkas)

- CNN klasifikasi usulan: tiga blok Conv2D (32, 64, 128, 3×3), ReLU, pooling, global average pooling, dense softmax.
- Pelatihan: Adam lr 0,001, batch 16/32, maksimal 30 epoch dengan early stopping.
- Split: resmi jika ada; jika tidak, 70/15/15 stratified atau berdasarkan grup sumber.
- Kontrol: split, seed, arsitektur dan aturan evaluasi konsisten; jangan gunakan test untuk tuning.
- Reproduksibilitas: catat sumber dan versi data, daftar sampel/split, parameter, seed, pustaka, waktu komputasi.
- Laporan 5–8 halaman: (1) masalah & tujuan, (2) dataset & EDA, (3) metode & tiga skenario, (4) hasil, (5) jawaban lima pertanyaan, (6) keterbatasan & kesimpulan, (7) referensi & kontribusi.
- Rubrik: formulasi masalah 20%, pipeline 25%, evaluasi & analisis 25%, komunikasi 15%, kolaborasi 15%.
