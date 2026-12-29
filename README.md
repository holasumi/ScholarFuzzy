<div align="center">

# ScholarFuzzy

**Sistem keputusan kelayakan penerima beasiswa berbasis logika fuzzy dengan model Mamdani dan Sugeno**

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/holasumi/ScholarFuzzy/blob/main/ScholarFuzzy.ipynb)
![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Jupyter Notebook](https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white)

[Gambaran umum](#gambaran-umum) •
[Flowchart](#flowchart) •
[Cara kerja](#cara-kerja) •
[Hasil pengujian](#hasil-pengujian) •
[Cara menjalankan](#cara-menjalankan)

</div>

## Gambaran umum

ScholarFuzzy mengolah 4 data pemohon beasiswa menjadi satu **Nilai Kelayakan (NK)** dari 0 sampai 100. Pemohon dinyatakan **LAYAK** jika NK ≥ 60. Nilainya dihitung dengan dua model, Mamdani dan Sugeno, supaya hasil keduanya bisa dibandingkan.

| | Parameter | Rentang | Nilai linguistik |
|---|---|---|---|
| Input 1 | IPK | 0–4 | rendah, sedang, tinggi |
| Input 2 | Penghasilan orang tua (juta rupiah per bulan) | 0–15 | rendah, sedang, tinggi |
| Input 3 | Skor motivasi | 0–100 | rendah, sedang, tinggi |
| Input 4 | Skor literasi finansial | 0–100 | rendah, sedang, tinggi |
| Output | Nilai Kelayakan (NK) | 0–100 | rendah, sedang, tinggi |

## Flowchart

<p align="center">
  <img src="img/flowchart.png" alt="Flowchart sistem ScholarFuzzy" width="480">
</p>

## Dataset

Dataset berisi 2.000 pemohon: 538 berlabel Layak dan 1.462 berlabel Tidak Layak. Empat kolom yang paling berhubungan dengan label Layak dipilih sebagai input.

<p align="center">
  <img src="img/korelasi-input.png" alt="Grafik korelasi setiap kolom dengan label Layak" width="680">
</p>

## Cara kerja

Contoh di bagian ini memakai satu pemohon dengan IPK 3,4, penghasilan orang tua 3 juta, motivasi 80, dan literasi finansial 65.

### 1. Fuzzifikasi

Setiap angka input diubah menjadi nilai linguistik dan derajat keanggotaannya, dengan fungsi segitiga dan trapesium.

| | |
|:---:|:---:|
| <img src="img/keanggotaan-ipk.png" alt="Fungsi keanggotaan IPK"> | <img src="img/keanggotaan-penghasilan.png" alt="Fungsi keanggotaan penghasilan orang tua"> |
| <img src="img/keanggotaan-motivasi.png" alt="Fungsi keanggotaan skor motivasi"> | <img src="img/keanggotaan-literasi.png" alt="Fungsi keanggotaan skor literasi finansial"> |

<p align="center">
  <img src="img/keanggotaan-output.png" alt="Fungsi keanggotaan Nilai Kelayakan" width="480">
</p>

### 2. Aturan fuzzy

Empat input dengan tiga nilai linguistik menghasilkan 3 × 3 × 3 × 3 = **81 aturan**. Isi setiap kotak adalah Nilai Kelayakan dari aturan tersebut.

<p align="center">
  <img src="img/matriks-aturan.png" alt="Matriks 81 aturan fuzzy" width="820">
</p>

### 3. Inferensi

- **AND = minimum:** derajat sebuah aturan adalah nilai terkecil dari keempat inputnya.
- **OR = maksimum:** jika beberapa aturan menghasilkan NK yang sama, diambil derajat yang terbesar.

<p align="center">
  <img src="img/contoh-inferensi.png" alt="Kombinasi nilai linguistik pemohon contoh pada tahap inferensi" width="820">
</p>

Hasil inferensi pemohon contoh: NK rendah 0,00, NK sedang 0,20, dan NK tinggi 0,60.

### 4. Defuzzifikasi

**Mamdani** memotong grafik NK (clipping), menggabungkannya (agregasi), lalu menghitung centroid dengan 10 titik sampel.

<p align="center">
  <img src="img/defuzzifikasi-mamdani.png" alt="Clipping, agregasi, dan centroid model Mamdani" width="820">
</p>

**Sugeno** orde nol memakai satu angka tetap (singleton) untuk setiap NK, yaitu 25, 50, dan 75, lalu menghitung weighted average.

<p align="center">
  <img src="img/defuzzifikasi-sugeno.png" alt="Singleton setiap NK pada model Sugeno" width="520">
</p>

### 5. Keputusan

| Model | Nilai Kelayakan | Keputusan |
|---|:---:|:---:|
| Mamdani | 74,12 | LAYAK |
| Sugeno | 68,75 | LAYAK |

## Hasil pengujian

Ambang 60 dipilih dari 70% data latih. Hasil di bawah diukur pada 30% data uji, yaitu 600 pemohon.

| Model | Akurasi | Presisi | Recall | F1 |
|---|:---:|:---:|:---:|:---:|
| Mamdani | 80,3% | 59,9% | **80,7%** | **68,8%** |
| Sugeno | **81,5%** | **64,9%** | 67,7% | 66,3% |

<p align="center">
  <img src="img/hasil-pengujian.png" alt="Perbandingan keputusan sistem dengan label dataset" width="680">
</p>

Mamdani menemukan lebih banyak pemohon yang benar-benar layak, sedangkan Sugeno lebih jarang salah meloloskan pemohon. Keduanya memberi keputusan yang sama pada 93,2% dari seluruh data.

## Cara menjalankan

### Google Colab

1. Klik tombol **Open in Colab** di bagian atas.
2. Pilih **Runtime → Run all**. Dataset diunduh otomatis.
3. Isi data pemohon di bagian 10 untuk mengecek kelayakan.

### Komputer sendiri

```bash
git clone https://github.com/holasumi/ScholarFuzzy.git
cd ScholarFuzzy
pip install -r requirements.txt
jupyter notebook ScholarFuzzy.ipynb
```

## Struktur repositori

```text
ScholarFuzzy/
├── ScholarFuzzy.ipynb   # program utama
├── README.md            # penjelasan proyek
├── requirements.txt     # pustaka yang dibutuhkan
└── img/                 # flowchart dan gambar hasil program
```
