"""Pengujian tambahan ScholarFuzzy untuk Bagian V laporan.

Letakkan file ini di folder yang sama dengan ScholarFuzzy.ipynb, lalu jalankan:
    pip install -r requirements.txt
    python pengujian_tambahan.py
Semua fungsi diambil langsung dari notebook, sehingga yang diuji adalah program yang sama.
"""
import contextlib, io, itertools, json
import matplotlib
matplotlib.use("Agg")
import numpy as np

# Jalankan semua sel kode notebook, kecuali sel terakhir yang meminta input
notebook = json.load(open("ScholarFuzzy.ipynb", encoding="utf-8"))
kode = ["".join(sel["source"]) for sel in notebook["cells"] if sel["cell_type"] == "code"]
with contextlib.redirect_stdout(io.StringIO()):
    exec("\n\n".join(k for k in kode if "tanya_angka" not in k))

KASUS = {
    1: {"ipk": 3.4, "penghasilan": 3, "motivasi": 80, "literasi": 65},
    2: {"ipk": 2.8, "penghasilan": 6, "motivasi": 70, "literasi": 50},
    3: {"ipk": 3.25, "penghasilan": 3.25, "motivasi": 67.5, "literasi": 50},   # titik potong
    "minimum": {"ipk": 0, "penghasilan": 0, "motivasi": 0, "literasi": 0},
    "maksimum": {"ipk": 4, "penghasilan": 15, "motivasi": 100, "literasi": 100},
}

def titik(jarak):
    """Titik sampel berjarak sama, dari jarak sampai 100 (10 -> 10, 20, ..., 100)."""
    return np.arange(1, round(100 / jarak) + 1) * jarak

def ukuran(diputus, label):
    b, s = int((diputus & label).sum()), int((~diputus & label).sum())
    p, n = int((diputus & ~label).sum()), int((~diputus & ~label).sum())
    return f"akurasi {(b+n)/len(label):.1%}  presisi {b/(b+p):.1%}  recall {b/(b+s):.1%}  F1 {2*b/(2*b+p+s):.1%}  [{b} {s} {p} {n}]"

print("A. STUDI KASUS")
for nama, kasus in KASUS.items():
    print(f"\nKasus {nama}: {kasus}")
    for k, v in fuzzifikasi_pemohon(kasus).items():
        print("  ", k, {n: round(float(d), 2) for n, d in v.items()})
    print("   aturan aktif:", [(n, a["nk"], round(float(m), 2)) for n, a, m in aturan_terpakai(kasus)])
    print("   inferensi:", {n: round(float(d), 2) for n, d in inferensi(kasus).items()})
    print(f"   Mamdani {mamdani(kasus):.2f}  Sugeno {sugeno(kasus):.2f}")
    print("   titik sampel 10/20/50/100:", [round(float(mamdani(kasus, titik(j))), 2) for j in (10, 5, 2, 1)])

print("\nB. PENGARUH TITIK SAMPEL PADA 600 DATA UJI")
uji = data_uji.copy()
for j in (10, 5, 1):
    nk = np.array([mamdani(p, titik(j)) for p in uji[INPUT].to_dict("records")])
    print(f"{len(titik(j)):>4} titik: {ukuran(nk >= AMBANG, uji['layak'])}  keputusan berubah {int(((nk >= AMBANG) != (uji['mamdani'] >= AMBANG)).sum())}")

print("\nC. PEMBANDING ATURAN TEGAS (IPK>=3; penghasilan<=4,5; motivasi>=75; literasi>=60)")
def terpenuhi(t):
    return (t.ipk >= 3).astype(int) + (t.penghasilan <= 4.5) + (t.motivasi >= 75) + (t.literasi >= 60)
for k in (1, 2, 3, 4):
    print(f"minimal {k} syarat | latih: {ukuran(terpenuhi(data_latih) >= k, data_latih['layak'])}")
    print(f"                   | uji  : {ukuran(terpenuhi(uji) >= k, uji['layak'])}")
for m in ("mamdani", "sugeno"):
    print(f"{m:<17}  | uji  : {ukuran(uji[m] >= AMBANG, uji['layak'])}")

print("\nD. KEMONOTONAN (input membaik, NK seharusnya tidak turun)")
kisi = {"ipk": np.linspace(2.4, 3.6, 7), "penghasilan": np.linspace(1.5, 7.5, 7),
        "motivasi": np.linspace(55, 95, 6), "literasi": np.linspace(35, 85, 6)}
for nama, model in (("mamdani", mamdani), ("sugeno", sugeno)):
    hasil = np.array([model(dict(zip(INPUT, v))) for v in itertools.product(*kisi.values())]).reshape([len(v) for v in kisi.values()])
    turun, banyak, terburuk = 0, 0, 0
    for sumbu, k in enumerate(INPUT):
        beda = np.diff(hasil, axis=sumbu) * (-1 if k == "penghasilan" else 1)
        turun += int((beda < -1e-6).sum()); banyak += beda.size; terburuk = min(terburuk, float(beda.min()))
    print(f"{nama}: {turun} dari {banyak} langkah turun ({turun/banyak:.1%}), penurunan terbesar {-terburuk:.2f}")
for i in (3.0, 3.2):
    p = {"ipk": i, "penghasilan": 2.5, "motivasi": 87, "literasi": 35}
    print("  contoh", p, {n: round(float(d), 2) for n, d in inferensi(p).items()}, f"Mamdani {mamdani(p):.2f} Sugeno {sugeno(p):.2f}")

print("\nE. KASUS KURANG WAJAR DAN KOLOM YANG TIDAK DIPAKAI")
for idx in (1923, 144, 653):
    b = data.loc[idx]; print("  data", idx, {k: round(float(b[k]), 2) for k in INPUT}, "label layak:", bool(b.layak), f"Mamdani {b.mamdani:.2f} Sugeno {b.sugeno:.2f}")
hukum = dataset["Pernah_Melawan_Hukum"] == "Ya"
surat = dataset["Surat_Rekomendasi"] == "Ada"
print("  pernah melawan hukum:", int(hukum.sum()), "pemohon, layak:", int(data.layak[hukum].sum()))
for m in ("mamdani", "sugeno"): print("   tetap diputus layak oleh", m, int((data[m][hukum] >= AMBANG).sum()))
print(f"  layak jika ada surat rekomendasi {data.layak[surat].mean():.1%}, tanpa surat {data.layak[~surat].mean():.1%}")
beda = uji[(uji.mamdani >= AMBANG) != (uji.sugeno >= AMBANG)]
print("  keputusan berbeda pada data uji:", len(beda), "| Mamdani layak:", int((beda.mamdani >= AMBANG).sum()), "| label layak:", int(beda.layak.sum()))
for lab, m in (("rendah (<=2 juta)", data.penghasilan <= 2), ("tinggi (>=7 juta)", data.penghasilan >= 7)):
    print(f"  penghasilan {lab}: {int(m.sum())} data, label layak {data.layak[m].mean():.1%}, Mamdani {(data.mamdani[m]>=AMBANG).mean():.1%}, Sugeno {(data.sugeno[m]>=AMBANG).mean():.1%}")
print(data[INPUT].quantile([0, .25, .5, .75, 1]).round(2))
