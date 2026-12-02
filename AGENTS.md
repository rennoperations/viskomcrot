# Panduan untuk asisten AI

Repo ini adalah Proyek Akhir Visi Komputer (KEB1412) Kelompok 3. Bahasa laporan: **Bahasa Indonesia**. Baca `README.md` dan `docs/panduan_proyek3.md` sebelum membantu.

## Batasan yang tidak boleh diubah (dari panduan dosen)

- **Kelas:** tepat 3 kelas, yaitu healthy, early_blight, late_blight. Jangan memakai 10 kelas tomat PlantVillage.
- **Data:** 900 citra sesuai `data/dataset_split.csv`. Jangan mengambil sampel ulang atau mengubah split tanpa keputusan kelompok.
- **Eksperimen:** tepat 3, yaitu E1 referensi PNG, E2 JPEG q70, E3 JPEG q20. Jangan menambah wavelet, quality lain, atau augmentasi kompresi sebagai eksperimen utama.
- **Training:** CNN dilatih **satu kali** pada citra train asli. Kompresi **hanya** diterapkan pada citra test (berpasangan).
- **Encoder:** E2 dan E3 di-encode dari array referensi E1 dengan encoder JPEG yang sama.
- **Test set:** jangan dipakai untuk tuning. Pilih parameter hanya dari train/val.
- **Hiperparameter:** tidak perlu pencarian luas atau perbandingan banyak arsitektur.
- **Pustaka:** Python, OpenCV/scikit-image, TensorFlow/Keras (atau PyTorch).
- **Reproduksibilitas:** seed 1074. Catat versi pustaka, parameter, dan waktu komputasi.

## Kesalahan yang harus dihindari

- Menyebut E1 sebagai "citra asli tanpa kompresi". Citra PlantVillage sudah JPEG. Sebut "referensi tanpa kompresi tambahan".
- Menyimpulkan "PSNR/SSIM rendah ⇒ akurasi rendah" tanpa bukti. Ini justru pertanyaan analisis 4.
- Melaporkan selisih accuracy kecil sebagai bermakna. Test hanya 135 citra. Pertimbangkan uji McNemar (data berpasangan) atau beberapa seed.
- Mengarang hasil eksperimen. Semua angka harus berasal dari notebook yang dijalankan.
- Mengklaim lisensi dataset tanpa verifikasi.

## Konvensi

- **Label:** healthy=0, early_blight=1, late_blight=2.
- **ID citra:** `TMT-HE-001..300`, `TMT-EA-301..600`, `TMT-LA-601..900` (kolom `id` di CSV).
- **Compression ratio:** `ukuran_png_referensi / ukuran_jpeg`.
- **PSNR/SSIM:** dihitung pada RGB uint8 terhadap referensi E1. Untuk SSIM gunakan `skimage.metrics.structural_similarity(..., channel_axis=2, data_range=255)`.
- **Luaran wajib:** grafik quality vs ukuran file, PSNR/SSIM, dan macro-F1, ditambah contoh artefak pada area lesi.

## Keputusan yang masih terbuka

- Verifikasi lisensi PlantVillage (minggu 1).
- Penanganan 5 pasangan near-duplicate di `data/near_duplicates.csv`. Dua pasang terbagi ke split berbeda (TMT-LA-655 val vs TMT-LA-719 train, dan train vs test), yang berpotensi menyebabkan kebocoran. Opsinya: pindahkan pasangan ke split yang sama, atau dokumentasikan sebagai keterbatasan.
- Kriteria "kompromi terbaik" ditetapkan **sebelum** melihat hasil test, misalnya quality terendah dengan penurunan macro-F1 ≤ 2 poin dari E1.
