# Proyek 3 — Pengaruh Kompresi JPEG terhadap Klasifikasi Penyakit Daun Tomat dengan CNN

Proyek Akhir **KEB1412 Visi Komputer 2026/2027**, Kelompok 3. Durasi 3 minggu, bobot 15% nilai akhir, presentasi pekan ke-15.

> Untuk asisten AI: baca [`AGENTS.md`](AGENTS.md) terlebih dahulu. Isinya batasan proyek yang **tidak boleh diubah**.

## Inti proyek (satu kalimat)

Satu CNN dilatih **sekali** pada citra asli, lalu diuji pada **test set yang sama** dalam tiga versi (referensi PNG, JPEG q70, JPEG q20). Tujuannya menjawab apakah penurunan kualitas visual akibat JPEG (PSNR/SSIM) **selalu** diikuti penurunan performa CNN (accuracy/macro-F1), serta quality mana yang memberi **kompromi terbaik** antara ukuran file dan performa.

Yang diuji adalah **ketahanan model terhadap citra uji terkompresi**. Proyek ini tidak membandingkan jenis kompresi dan tidak melatih model pada citra terkompresi.

## Anggota

| No | Nama | NIM | Tanggung jawab |
|---|---|---|---|
| 1 | Razka Rafa Ramadhan | M0405241002 | Data: verifikasi dataset & lisensi, sampling, split, EDA |
| 2 | Sarah Aliyah | M0405241016 | Kompresi: pipeline E1–E3, ukuran file, compression ratio |
| 3 | Alifia Rahmah | M0405241064 | Kualitas citra: PSNR, SSIM, contoh artefak, grafik |
| 4 | Malika Azkia Kindah | M0405241066 | Model CNN: training, evaluasi accuracy/macro-F1/confusion matrix |
| 5 | Muhammad Reza Ramadhan | M0405241074 | Koordinator: integrasi, analisis kesalahan, laporan, slide |

## Dataset

- **Sumber:** PlantVillage (Hughes & Salathé, 2015), https://github.com/spMohanty/PlantVillage-Dataset, folder `raw/color`, commit `7f7ecc7e1eaca78107e3affe7cb5abd9427e139a`.
- **Kelas (hanya 3, sesuai panduan):** `healthy` (0), `early_blight` (1), `late_blight` (2).
- **Jumlah:** 900 citra, 300 per kelas, dipilih acak tanpa pengembalian dengan `random.Random(1074)`.
- **Split:** stratified 70/15/15, yaitu 210 train / 45 val / 45 test per kelas (total 630/135/135).
- **Karakteristik:** semua 256×256 piksel, RGB 8-bit, **format JPEG**, 900 hash MD5 unik.
- **Daftar lengkap:** [`data/dataset_split.csv`](data/dataset_split.csv) (dan versi Excel [`data/Lampiran_Dataset_Proyek3_PlantVillage_Tomat.xlsx`](data/Lampiran_Dataset_Proyek3_PlantVillage_Tomat.xlsx)).
- **Contoh visual:** [`figures/grid_healthy.jpg`](figures/grid_healthy.jpg), [`figures/grid_early_blight.jpg`](figures/grid_early_blight.jpg), [`figures/grid_late_blight.jpg`](figures/grid_late_blight.jpg). Nomor pada grid sama dengan kolom `no` di CSV.
- **Lisensi:** tidak tercantum di README repositori PlantVillage, sehingga **wajib diverifikasi di minggu 1**.

Ketersediaan di repositori: healthy 1.591, early blight 1.000, late blight 1.909 citra.

## Desain eksperimen (wajib, tepat 3)

| Kode | Citra uji | Keterangan |
|---|---|---|
| E1 | Referensi PNG | JPEG sumber di-decode lalu disimpan sebagai PNG (lossless). **Tanpa kompresi tambahan.** |
| E2 | JPEG quality 70 | Di-encode dari array referensi E1 |
| E3 | JPEG quality 20 | Di-encode dari array referensi E1 |

Prosedurnya:
1. Latih CNN **satu kali** pada citra train asli. Val dipakai untuk early stopping. **Test tidak dipakai untuk tuning.**
2. Buat E1/E2/E3 **berpasangan**, artinya citra test yang sama dengan dimensi sama. Gunakan **encoder JPEG yang sama** (misalnya `cv2.imencode`) untuk E2 dan E3.
3. Evaluasi model yang sama pada ketiga versi.

### Metrik

| Kelompok | Metrik |
|---|---|
| Penyimpanan | Ukuran file (byte), compression ratio = ukuran PNG referensi / ukuran JPEG |
| Kualitas citra | PSNR, SSIM terhadap referensi E1 (PSNR E1 = ∞ karena identik) |
| Klasifikasi | Accuracy, macro-F1, confusion matrix |

### CNN dasar (usulan panduan)

Tiga blok Conv2D (32, 64, 128 filter, kernel 3×3) + ReLU + pooling → global average pooling → Dense softmax 3 kelas. Adam lr 0,001, batch 32, maks 30 epoch, early stopping. **Tidak perlu** pencarian hiperparameter luas atau perbandingan banyak arsitektur.

## Lima pertanyaan analisis (wajib, berbasis bukti)

1. Bagaimana kompresi memengaruhi ukuran file dan detail gejala penyakit?
2. Bagaimana kualitas JPEG memengaruhi PSNR dan SSIM?
3. Bagaimana perubahan kualitas citra memengaruhi performa CNN?
4. Apakah kualitas visual yang lebih rendah **selalu** menurunkan performa klasifikasi? Tunjukkan bukti.
5. Tingkat kualitas JPEG mana yang memberikan kompromi terbaik pada kondisi yang diuji?

## Luaran

- **Grafik wajib:** quality JPEG vs ukuran file, quality vs PSNR/SSIM, dan quality vs macro-F1.
- **Contoh artefak:** perbesaran area lesi pada E1/E2/E3.
- **Notebook:** dapat dijalankan ulang, plus laporan teknis 5–8 halaman, slide, daftar sumber data, dan catatan kontribusi.
- **Tidak ada target akurasi minimum.** Kualitas analisis lebih penting daripada angka tertinggi.

## Jadwal

| Minggu | Aktivitas | Luaran |
|---|---|---|
| 1 | Verifikasi dataset & lisensi, EDA, split, CNN baseline | Notebook EDA, daftar split, rancangan eksperimen, hasil baseline |
| 2 | Implementasi E1–E3, evaluasi, visualisasi | Notebook eksperimen, tabel metrik, hasil visual |
| 3 | Analisis kesalahan, jawaban 5 pertanyaan, kesimpulan | Notebook final, laporan, slide, catatan kontribusi |

## Catatan kritis

Feedback dosen meminta kelompok berpikir kritis. Rinciannya ada di [`docs/catatan_kritis.md`](docs/catatan_kritis.md). Ringkasnya:

- Citra sumber **sudah JPEG**, jadi E1 adalah "referensi tanpa kompresi tambahan", **bukan** "citra asli tanpa kompresi".
- PSNR/SSIM mengukur kemiripan piksel/struktur, **bukan** kemampuan klasifikasi. Hubungan keduanya justru yang diuji.
- Test set kecil (135 citra): 1 salah klasifikasi setara ≈0,74% accuracy. Selisih kecil belum tentu bermakna.
- Ada 5 pasang foto dari daun yang sama ([`data/near_duplicates.csv`](data/near_duplicates.csv)), 2 di antaranya terbagi ke split yang berbeda.

## Struktur repo

```
data/       daftar 900 citra + split (CSV/XLSX), pasangan near-duplicate
docs/       proposal (DOCX/PDF), panduan Proyek 3, catatan kritis
figures/    grid contoh citra per kelas, pasangan near-duplicate
scripts/    sample_dataset.py (sampling & split, reproducible) + daftar file repo sumber
notebooks/  (diisi) notebook EDA, eksperimen, final
```

## Reproduksi dataset

```bash
pip install -r requirements.txt
cd scripts && python sample_dataset.py   # mengunduh 900 citra ke scripts/img/ dan menulis rows.json
```

Skrip membaca daftar file dari `scripts/trees/` (snapshot GitHub tree API pada commit di atas), sehingga sampel yang dihasilkan sama persis dengan `data/dataset_split.csv`.
