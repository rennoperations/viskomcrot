# Catatan kritis Proyek 3

## 1. Apa yang sebenarnya diuji
- **Satu jenis kompresi:** yang dibandingkan hanya JPEG pada tiga tingkat quality, bukan beberapa jenis kompresi.
- **Ketahanan model:** model dilatih pada citra berkualitas penuh dan diuji pada citra terkompresi, jadi yang diukur adalah ketahanannya terhadap *distribution shift*. Hasilnya bisa berbeda bila model dilatih dengan citra terkompresi, tetapi hal itu di luar cakupan proyek.
- **Peran PSNR/SSIM:** keduanya mengukur kemiripan dengan referensi, bukan informasi diagnostik. Inti proyek adalah menguji apakah kedua jenis ukuran ini sejalan.

## 2. Referensi tidak bebas kompresi
- **Citra sumber:** PlantVillage `raw/color` sudah berformat JPEG.
- **E1:** hasil decode JPEG sumber yang disimpan sebagai PNG. Isinya identik piksel dengan sumber, tetapi tetap membawa artefak kompresi sumber.
- **E2/E3:** merupakan kompresi ganda. Bila quality sumber ≈ 70–75, E2 mungkin hampir identik dengan E1. Perkirakan quality sumber dari tabel kuantisasi untuk membantu interpretasi.
- **Compression ratio:** rasio dihitung terhadap PNG, yang jauh lebih besar dari JPEG sumber (rata-rata ±16,7 KB). Akibatnya rasio terlihat besar. Laporkan juga ukuran JPEG sumber sebagai konteks.

## 3. Statistik
- **Ukuran test:** test = 135 citra (45/kelas). Satu citra ≈ 0,74% accuracy dan ≈ 2,2% recall per kelas.
- **Uji signifikansi:** prediksi E1/E2/E3 berpasangan, sehingga uji McNemar cocok untuk mengecek apakah perbedaannya bermakna.
- **Variasi seed:** bila waktu cukup, ulangi training dengan beberapa seed dan laporkan rerata ± simpangan baku.

## 4. Analisis per kelas
- **Confusion matrix:** periksa apakah early blight ↔ late blight makin sering tertukar pada q20.
- **Pembeda kelas:** early blight memiliki cincin konsentris dengan halo kuning, sedangkan late blight memiliki lesi besar tak beraturan yang tampak basah, dengan tepi kabur dan lapisan putih halus. Ciri-ciri ini berupa detail frekuensi tinggi yang rawan hilang karena kuantisasi DCT.
- **Bukti visual:** tampilkan perbesaran area lesi untuk citra yang benar di E1 tetapi salah di E3.

## 5. Validitas data
- **Kondisi pengambilan:** foto lab berlatar polos membatasi generalisasi ke foto lapangan. CNN mungkin juga memakai petunjuk latar atau pencahayaan.
- **Near-duplicate:** 5 pasang foto berasal dari daun yang sama (`data/near_duplicates.csv`, `figures/near_duplicate_pairs.png`), dan 2 di antaranya lintas split. Ini berpotensi kebocoran ringan yang menaikkan skor val/test.
- **Rentang quality:** hanya 3 titik quality, cukup untuk melihat arah, tetapi tidak cukup untuk menentukan ambang yang presisi.

## 6. "Kompromi terbaik" harus didefinisikan
- **Tentukan di awal:** kriteria ditetapkan sebelum melihat hasil test, misalnya quality terendah dengan penurunan macro-F1 ≤ 2 poin dibanding E1, lalu pilih yang ukuran file-nya paling kecil.
