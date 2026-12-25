# ScholarFuzzy

Sistem fuzzy untuk mengukur kelayakan penerima beasiswa dengan logika fuzzy. Sistem mengolah **4 parameter input** menjadi **1 skor kelayakan (0–100)** dengan metode inferensi Mamdani dan Sugeno.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/holasumi/ScholarFuzzy/blob/main/ScholarFuzzy.ipynb)

## Variabel

| | Variabel | Rentang |
|---|---|---|
| Input 1 | IPK | 0–4 |
| Input 2 | Penghasilan orang tua (juta rupiah/bulan) | 0–15 |
| Input 3 | Skor motivasi tertulis | 0–100 |
| Input 4 | Skor literasi finansial | 0–100 |
| **Output** | **Skor kelayakan** (layak jika ≥ 60) | **0–100** |

Setiap variabel memiliki tiga himpunan fuzzy: rendah, sedang, dan tinggi.

## Diagram alir

<p align="center">
  <img src="img/flowchart.png" alt="Diagram alir sistem ScholarFuzzy" width="350">
</p>

## Cara kerja

1. **Fuzzifikasi** dengan fungsi keanggotaan segitiga dan trapesium.
2. **Basis aturan** berisi 3⁴ = 81 aturan yang disusun dengan sistem poin berbobot. IPK dan penghasilan berbobot 2, input lain berbobot 1.
3. **Inferensi** Mamdani (min–max, centroid) dan Sugeno orde nol (rata-rata terbobot).
4. **Keputusan** layak atau tidak layak berdasarkan ambang 60.

## Cara menjalankan

1. Klik tombol **Open in Colab** di atas.
2. Pilih **Runtime → Run all**. Dataset diunduh otomatis.
3. Isi data pemohon pada bagian 8 untuk mengecek kelayakan.

Pustaka yang dipakai: NumPy, pandas, dan Matplotlib.
