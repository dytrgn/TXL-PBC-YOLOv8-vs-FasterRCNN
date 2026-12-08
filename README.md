
# 🩸 TXL-PBC: YOLOv8 vs Faster R-CNN

> Analisis Trade-off Akurasi dan Latensi Detektor Objek Ringan One-Stage (YOLOv8) dan Two-Stage (Faster R-CNN) untuk Penghitungan Sel Darah Otomatis pada Sumber Daya Komputasi Terbatas.

![Task](https://img.shields.io/badge/Task-Object%20Detection-2563eb)
![Dataset](https://img.shields.io/badge/Dataset-TXL--PBC-0f766e)
![Experiments](https://img.shields.io/badge/Experiments-30%20Runs-blue)
![Framework](https://img.shields.io/badge/Framework-PyTorch-ee4c2c)
![Runtime](https://img.shields.io/badge/Runtime-Google%20Colab-f9ab00)
![Python](https://img.shields.io/badge/Language-Python-3776AB?logo=python)

**Deep Learning for Image – Computer Vision Lanjutan (DLCVL)**

Kelompok 4 | Topik T1C  
Program Studi Sistem Informasi  
Fakultas Teknik – Universitas Trunojoyo Madura

---

## 📑 Daftar Isi

- [Tentang Penelitian](#-tentang-penelitian)
- [Tujuan Penelitian](#-tujuan-penelitian)
- [Dataset](#-dataset)
- [Metodologi](#-metodologi)
- [Konfigurasi Eksperimen](#-konfigurasi-eksperimen)
- [Hasil Eksperimen](#-hasil-eksperimen)
- [Studi Ablasi](#-studi-ablasi)
- [Analisis Kesalahan dan Interpretabilitas](#-analisis-kesalahan-dan-interpretabilitas)
- [Struktur Repository](#-struktur-repository)
- [Instalasi dan Reproduksi](#-instalasi-dan-reproduksi)
- [Dokumentasi](#-dokumentasi)
- [Tim Penelitian](#-tim-penelitian)
- [Referensi](#-referensi)
- [Etika dan Keterbatasan](#-etika-dan-keterbatasan)

---

## 📖 Tentang Penelitian

Penelitian ini membandingkan performa detektor objek berbasis arsitektur **One-Stage (YOLOv8)** dan **Two-Stage (Faster R-CNN)** dalam mendeteksi dan menghitung sel darah pada citra apusan darah tepi menggunakan dataset TXL-PBC.

Penelitian berfokus pada analisis keseimbangan antara akurasi deteksi, galat penghitungan sel, dan latensi inferensi, khususnya pada perangkat dengan sumber daya komputasi terbatas.

Tiga jenis sel darah yang menjadi objek penelitian adalah:

- **White Blood Cell (WBC)** — Sel darah putih.
- **Red Blood Cell (RBC)** — Sel darah merah.
- **Platelet** — Trombosit.

Eksperimen dilakukan menggunakan 10 konfigurasi model dengan tiga random seed (42, 123, dan 2026), sehingga menghasilkan 30 run eksperimen utama.

Penelitian juga mencakup audit data leakage, studi ablasi satu faktor, analisis kesalahan, pengukuran efisiensi komputasi, dan interpretabilitas model menggunakan EigenCAM.

---

## 🎯 Tujuan Penelitian

1. Membandingkan akurasi deteksi dan latensi inferensi YOLOv8 dengan Faster R-CNN.
2. Menganalisis pengaruh perubahan resolusi masukan terhadap performa deteksi objek kecil.
3. Mengevaluasi pengaruh kapasitas model terhadap akurasi dan efisiensi komputasi.
4. Menganalisis pengaruh strategi fine-tuning dan augmentasi terhadap performa model.
5. Mengevaluasi galat penghitungan sel darah menggunakan MAE dan MAPE.
6. Mengidentifikasi konfigurasi model yang memenuhi target median latensi CPU di bawah 200 ms per citra.
7. Menganalisis karakteristik kesalahan deteksi dan interpretabilitas model.

---

## 📊 Dataset

Dataset yang digunakan dalam penelitian ini adalah **TXL-PBC (Peripheral Blood Cell Dataset)**.

Sumber dataset:

🔗 https://github.com/lugan113/TXL-PBC_Dataset

### Statistik Dataset

| Karakteristik | Jumlah |
|---|---:|
| Total citra | 1.260 |
| Anotasi awal | 18.143 |
| Baris anotasi duplikat yang dihapus | 47 |
| Total anotasi bersih | 18.096 |
| Jumlah kelas | 3 |

### Distribusi Kelas

| Class ID | Kelas | Jumlah Bounding Box | Persentase |
|---:|---|---:|---:|
| 0 | WBC | 1.291 | 7,1% |
| 1 | RBC | 16.262 | 89,9% |
| 2 | Platelet | 543 | 3,0% |
| | **Total** | **18.096** | **100%** |

Dataset memiliki karakteristik class imbalance yang cukup tinggi, terutama pada kelas platelet.

Sebanyak 43,6% objek platelet memiliki luas di bawah 32² piksel. Kondisi tersebut menjadi dasar evaluasi performa deteksi objek kecil menggunakan metrik AP_small.

### Pembagian Dataset

| Subset | Split Resmi | Split Bersih |
|---|---:|---:|
| Training | 882 | 882 |
| Validation | 252 | 237 |
| Testing | 126 | 119 |

Pembagian dataset menggunakan split resmi TXL-PBC dengan proporsi 70:20:10.

Pemeriksaan duplikat antarcitra dilakukan untuk mengurangi risiko kebocoran data pada proses validasi dan pengujian.

Daftar pembagian citra tersedia pada direktori [`splits/`](splits/), sedangkan bukti pemeriksaan duplikat tersedia pada [`audit/`](audit/).

> Dataset mentah dan anotasi lengkap tidak didistribusikan melalui repository ini. Pengguna dapat memperoleh dataset melalui repository resmi sesuai ketentuan lisensinya.

---

## 🔬 Metodologi

```mermaid
flowchart TD
    A[TXL-PBC Dataset] --> B[Exploratory Data Analysis]
    B --> C[Audit Data dan Deduplikasi]
    C --> D[Fixed Data Split]

    D --> E[YOLOv8]
    D --> F[Faster R-CNN]

    E --> G[Transfer Learning]
    F --> G

    G --> H[Training 3 Random Seeds]
    H --> I[Evaluasi Validation Bersih]
    I --> J[Seleksi Model dan Threshold]
    J --> K[Evaluasi Test Penuh dan Bersih]

    K --> L[Studi Ablasi]
    K --> M[Benchmark Efisiensi]
    K --> N[Analisis FP dan FN]
    K --> O[EigenCAM]

    L --> P[Analisis Trade-off Akurasi dan Latensi]
    M --> P
    N --> P
    O --> P
```

### Arsitektur Model

| Paradigma | Arsitektur |
|---|---|
| One-Stage | YOLOv8n |
| One-Stage | YOLOv8s |
| Two-Stage | Faster R-CNN MobileNetV3-Large-FPN |
| Two-Stage | Faster R-CNN ResNet-50-FPN |

Seluruh konfigurasi menggunakan transfer learning dengan bobot pralatih COCO.

### Metrik Evaluasi

| Kategori | Metrik |
|---|---|
| Object Detection | mAP@0.5, mAP@0.5:0.95 |
| Per-Class Evaluation | AP_WBC, AP_RBC, AP_platelet |
| Small Object Detection | AP_small |
| Classification Performance | Precision, Recall |
| Cell Counting | MAE, MAPE |
| Computational Efficiency | Parameters, CPU Latency, GPU Latency |
| Interpretability | EigenCAM |

Pemilihan model dan threshold penghitungan dilakukan berdasarkan validation set. Evaluasi test penuh dan test bersih menggunakan prediksi yang sama.

---

## ⚙️ Konfigurasi Eksperimen

| Run ID | Model | Resolusi | Fine-Tuning | Augmentasi |
|---|---|---:|---|---|
| R01 | YOLOv8n | 640 | Full | Geometris |
| R02 | YOLOv8s | 640 | Full | Geometris |
| R03 | Faster R-CNN MNv3-FPN | 640 | Full | Geometris |
| R04 | Faster R-CNN R50-FPN | 640 | Full | Geometris |
| R05 | YOLOv8n | 416 | Full | Geometris |
| R06 | YOLOv8n | 800 | Full | Geometris |
| R07 | Faster R-CNN MNv3-FPN | 640 | Frozen | Geometris |
| R08 | Faster R-CNN MNv3-FPN | 640 | Partial | Geometris |
| R09 | YOLOv8n | 640 | Full | Tanpa augmentasi |
| R10 | YOLOv8n | 640 | Full | Geometris + HSV kuat |

### Konfigurasi Umum

| Parameter | Nilai |
|---|---|
| Pretrained Weights | COCO |
| Random Seeds | 42, 123, 2026 |
| Maximum Epochs | 50 |
| Optimizer | AdamW |
| Learning Rate YOLO | 0,001429 |
| Learning Rate Faster R-CNN | 0,0002 |
| GPU | NVIDIA Tesla T4 |
| Platform | Google Colab |

Rincian konfigurasi dan protokol penelitian tersedia pada direktori [`configs/`](configs/).

---

## 📈 Hasil Eksperimen

Hasil berikut merupakan hasil evaluasi pada 119 citra test bersih dari arsip eksperimen `504d084b463363e74e65`.

Metrik akurasi dilaporkan dalam bentuk mean ± standard deviation dari tiga random seed. Latensi CPU merupakan nilai median hasil benchmark.

### Perbandingan Performa Model

| Run | mAP@0.5 | mAP@0.5:0.95 | AP_small | MAE RBC | CPU Latency |
|---|---:|---:|---:|---:|---:|
| R01 | 98.58 ± 0.17 | 86.54 ± 0.33 | 81.44 ± 0.60 | 1.20 ± 0.04 | 110.71 ms |
| R02 | 98.11 ± 0.28 | 86.72 ± 0.16 | 80.83 ± 1.41 | 1.20 ± 0.16 | 288.54 ms |
| R03 | 98.75 ± 0.04 | 82.93 ± 0.19 | 76.97 ± 0.79 | 1.08 ± 0.01 | 379.77 ms |
| R04 | 98.43 ± 0.08 | 84.74 ± 0.51 | 77.08 ± 1.97 | 1.25 ± 0.04 | 2264.83 ms |
| R05 | 97.90 ± 0.24 | 85.97 ± 0.44 | 81.36 ± 1.68 | 1.16 ± 0.08 | 53.84 ms |
| R06 | 98.09 ± 0.09 | 85.95 ± 1.13 | 80.31 ± 3.18 | 1.20 ± 0.16 | 174.81 ms |
| R07 | 96.34 ± 0.20 | 76.05 ± 0.48 | 65.81 ± 0.94 | 1.30 ± 0.04 | 466.22 ms |
| R08 | 98.60 ± 0.19 | 82.71 ± 0.06 | 78.34 ± 1.12 | 1.13 ± 0.05 | 375.00 ms |
| R09 | 97.37 ± 0.16 | 82.79 ± 0.21 | 78.11 ± 1.19 | 0.79 ± 0.04 | 140.99 ms |
| R10 | 97.12 ± 0.23 | 84.85 ± 0.34 | 77.83 ± 1.19 | 1.16 ± 0.04 | 127.97 ms |

### Model Terpilih

**R01 — YOLOv8n dengan resolusi 640 × 640 piksel**

![mAP](https://img.shields.io/badge/mAP-86.54%20points-blue)
![Latency](https://img.shields.io/badge/CPU%20Latency-110.71%20ms-green)
![Resolution](https://img.shields.io/badge/Resolution-640x640-orange)

R01 dipilih berdasarkan performa mAP pada validation set bersih dengan mempertimbangkan batas median latensi CPU di bawah 200 ms.

R02 memperoleh mAP test bersih tertinggi, sedangkan R05 menghasilkan median latensi CPU terendah. Hasil tersebut menunjukkan bahwa pemilihan konfigurasi model perlu mempertimbangkan kebutuhan operasional, bukan hanya nilai akurasi tertinggi.

### Evaluasi Per Kelas — R01

| Kelas | AP@0.5:0.95 | MAE | MAPE |
|---|---:|---:|---:|
| WBC | 88.07 ± 0.61 | 0.011 ± 0.010 | 1.12 ± 0.97% |
| RBC | 89.04 ± 0.16 | 1.202 ± 0.037 | 10.03 ± 0.56% |
| Platelet | 82.51 ± 0.31 | 0.053 ± 0.026 | 9.60 ± 0.88% |

MAPE dihitung pada citra dengan jumlah ground truth lebih dari nol.

### Trade-off Akurasi dan Latensi

<p align="center">
  <img src="results/figs/pareto.png" width="850" alt="Accuracy-Latency Pareto">
</p>

### Konvergensi Pelatihan

<p align="center">
  <img src="results/figs/konvergensi.png" width="850" alt="Training Convergence">
</p>

### Analisis Threshold

<p align="center">
  <img src="results/figs/MAE_threshold.png" width="850" alt="MAE Threshold Analysis">
</p>

Hasil evaluasi selengkapnya tersedia pada direktori [`results/hasil/`](results/hasil/) dan [`logs/`](logs/).

---

## 🧪 Studi Ablasi

Studi ablasi dilakukan dengan mengubah satu faktor pada setiap kelompok perbandingan.

| Faktor | Run Eksperimen | Dokumentasi |
|---|---|---|
| Resolusi masukan | R05, R01, R06 | [Hasil](results/hasil/ablasi_resolusi_bersih.csv) |
| Kapasitas model | R01, R02 | [Hasil](results/hasil/ablasi_kapasitas_bersih.csv) |
| Strategi fine-tuning | R07, R08, R03 | [Hasil](results/hasil/ablasi_fine_tuning_bersih.csv) |
| Augmentasi | R09, R01, R10 | [Hasil](results/hasil/ablasi_augmentasi_bersih.csv) |

Analisis studi ablasi digunakan untuk mengidentifikasi pengaruh perubahan resolusi, kapasitas model, strategi fine-tuning, dan augmentasi terhadap performa deteksi serta efisiensi komputasi.

---

## 🔍 Analisis Kesalahan dan Interpretabilitas

Analisis kesalahan dilakukan terhadap hasil deteksi model dengan mempertimbangkan karakteristik berikut:

- False Positive (FP).
- False Negative (FN).
- Objek terpotong pada tepi citra.
- Sel darah yang saling bertumpuk.
- Objek kecil dan kontras rendah.
- Variasi pewarnaan dan artefak citra.

Sebanyak 100 kasus telah melalui review manual yang terdokumentasi dalam [`audit/review_manual.csv`](audit/review_manual.csv).

Interpretabilitas model dianalisis menggunakan EigenCAM untuk memvisualisasikan area aktivasi fitur pada citra.

| Artefak | Akses |
|---|---|
| Galeri False Positive dan False Negative | [Google Drive](https://drive.google.com/drive/folders/1MyTmGieVsAs1KduXogOtERn5W2_yxD9b) |
| Visualisasi EigenCAM | [Google Drive](https://drive.google.com/file/d/1FT21qJT9ikstApldadzjXdmVomMG4y2F/view) |
| Review Manual | [CSV](audit/review_manual.csv) |

---

## 📁 Struktur Repository

```text
TXL-PBC-YOLOv8-vs-FasterRCNN/
│
├── audit/
│   ├── duplikat_val.csv
│   ├── duplikat_uji.csv
│   └── review_manual.csv
│
├── configs/
│   ├── run_configs.json
│   ├── environment.json
│   └── protokol.json
│
├── docs/
│   ├── Proposal_M1.pdf
│   ├── Proposal_M2.pdf
│   └── Draft_Laporan_Akhir_M3.pdf
│
├── logs/
│   ├── log_run.csv
│   └── results.csv
│
├── notebooks/
│   └── DLCVL_Kelompok_4.ipynb
│
├── results/
│   ├── hasil/
│   ├── figs/
│   ├── galeri/
│   └── cam/
│
├── scripts/
│   └── download_dataset.py
│
├── splits/
│   ├── train.txt
│   ├── val.txt
│   ├── val_bersih.txt
│   ├── test.txt
│   └── test_bersih.txt
│
├── weights/
│   └── README.md
│
├── .gitignore
├── README.md
├── MODEL_CARD.md
├── LEMBAR_KONTRIBUSI.md
├── SOURCE_MANIFEST.md
├── requirements.txt
└── requirements-lock.txt
```

---

## 🚀 Instalasi dan Reproduksi

### 1. Clone Repository

```bash
git clone https://github.com/dytrgn/TXL-PBC-YOLOv8-vs-FasterRCNN.git

cd TXL-PBC-YOLOv8-vs-FasterRCNN
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

Lingkungan eksperimen menggunakan Google Colab dengan GPU Tesla T4.

Informasi versi perangkat lunak tersedia pada:

- [`requirements.txt`](requirements.txt)
- [`requirements-lock.txt`](requirements-lock.txt)
- [`configs/environment.json`](configs/environment.json)

File requirements-lock.txt merupakan ekspor lingkungan Colab dan tidak menjamin kompatibilitas pada seluruh platform.

### 3. Persiapan Dataset

Unduh dataset melalui repository resmi:

https://github.com/lugan113/TXL-PBC_Dataset

Jalankan skrip persiapan dataset:

```bash
python scripts/download_dataset.py --output-dir data/TXL-PBC
```

Apabila dataset sudah tersedia dalam format ZIP:

```bash
python scripts/download_dataset.py --archive TXL-PBC_Dataset-master.zip --output-dir data/TXL-PBC
```

Reproduksi hasil arsip 504d memerlukan dataset dengan SHA-256 yang sesuai dengan konfigurasi pada [`configs/protokol.json`](configs/protokol.json).

Proses deduplikasi label dan konversi anotasi dilakukan melalui notebook penelitian.

### 4. Persiapan Model Weights

Bobot model tidak disimpan secara langsung pada repository.

Tautan checkpoint dan informasi checksum tersedia pada:

📦 [`weights/README.md`](weights/README.md)

Susun file pada Google Drive dengan struktur berikut:

```text
MyDrive/
├── DLCVL_M2/
│   ├── TXL-PBC_Dataset-master.zip
│   ├── splits/
│   └── runs/
└── DLCVL_M3/
    └── runs/
```

Checkpoint R01 menggunakan arsip M2, sedangkan R02–R10 menggunakan arsip M3 yang sesuai dengan protokol penelitian.

Untuk YOLOv8:

```text
runs/Rxx_sSEED/weights/best.pt
```

Untuk Faster R-CNN:

```text
runs/Rxx_sSEED/best.pt
```

Sertakan file meta.json dan results.csv asli yang tersedia pada masing-masing run.

### 5. Menjalankan Notebook

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/dytrgn/TXL-PBC-YOLOv8-vs-FasterRCNN/blob/main/notebooks/DLCVL_Kelompok_4.ipynb)

Aktifkan GPU pada Google Colab, kemudian jalankan notebook sesuai urutan berikut:

| Tahapan | Deskripsi |
|---|---|
| S00–S04 | Setup, data preparation, model configuration |
| E00 | Pemulihan checkpoint dan pemeriksaan hash |
| E01–E02 | Validasi, threshold selection, benchmark, model selection |
| E03–E05 | Test evaluation, bootstrap, hypothesis testing, ablation |
| E06–E07 | Visualisasi konvergensi, Pareto, dan analisis ukuran |
| E08 | Error analysis |
| CAM | EigenCAM |
| E09–E10 | ONNX export dan dokumentasi |

Untuk reproduksi tanpa pelatihan ulang, gunakan konfigurasi:

```python
BUILD_SPLITS = False
TRAIN_MISSING = False
```

Jalankan tahapan secara terkontrol dan hindari menimpa arsip eksperimen asli. Sel diagnostik, P01/P02, dan review manual tidak perlu dijalankan kembali kecuali diperlukan.

Hasil pengujian tidak digunakan untuk menentukan ulang hiperparameter maupun threshold.

---

## 📚 Dokumentasi

| Dokumen | Deskripsi |
|---|---|
| [Proposal M1](docs/Proposal_M1.pdf) | Perumusan masalah, hipotesis, dan rancangan eksperimen |
| [Laporan M2](docs/Proposal_M2.pdf) | Audit dataset dan evaluasi baseline |
| [Draft Laporan M3](docs/Draft_Laporan_Akhir_M3.pdf) | Laporan akhir penelitian |
| [Model Card](MODEL_CARD.md) | Informasi model, performa, dan keterbatasan |
| [Lembar Kontribusi](LEMBAR_KONTRIBUSI.md) | Pembagian tanggung jawab anggota |
| [Source Manifest](SOURCE_MANIFEST.md) | Penelusuran sumber artefak eksperimen |

### Catatan Reproduksibilitas

Repository menggunakan hasil evaluasi arsip `504d084b463363e74e65`.

Terdapat perbedaan nilai benchmark latensi dan jumlah replikasi bootstrap antara arsip CSV yang tersedia dan draf laporan M3. Tabel pada README mengikuti arsip CSV tersebut.

Draf M3 mencantumkan 10.000 replikasi bootstrap, sedangkan file hipotesis_paired.csv yang disertakan mencatat 1.000 replikasi.

Detail penelusuran artefak tersedia pada [catatan dokumentasi](docs/README.md) dan [Source Manifest](SOURCE_MANIFEST.md).

Verifikasi reproduksi inferensi secara end-to-end masih diperlukan.

---

## 👥 Tim Penelitian

### DLCVL — Kelompok 4

| Nama | NIM | Kontribusi |
|---|---|---|
| Adytta Putra Tarigan | 240441100139 | Ablasi resolusi, benchmark latensi, Pareto, dan repository |
| Wahyu Hidayatullah | 240441100117 | YOLOv8, ablasi kapasitas, dan metrik penghitungan sel |
| Reva Pramaulidia | 240441100131 | Faster R-CNN, konversi COCO, dan ablasi fine-tuning |
| Rizqita Martha Amalia | 240441100027 | Audit data, augmentasi, analisis FP/FN, dan EigenCAM |

### Dosen Pengampu

**Dr. Wahyudi Setiawan, S.Kom., M.Kom.**

Program Studi Sistem Informasi  
Fakultas Teknik  
Universitas Trunojoyo Madura

---

## 📖 Referensi

1. Gan, Li, & Wang. TXL-PBC Dataset.  
   https://github.com/lugan113/TXL-PBC_Dataset

2. TXL-PBC Research Paper.  
   https://arxiv.org/abs/2407.13214

3. Ultralytics YOLO.  
   https://github.com/ultralytics/ultralytics

4. PyTorch.  
   https://pytorch.org/

5. TorchMetrics.  
   https://github.com/Lightning-AI/torchmetrics

6. Referensi metode dan literatur penelitian lainnya tersedia pada daftar pustaka [laporan penelitian](docs/Draft_Laporan_Akhir_M3.pdf).

---

## ⚠️ Etika dan Keterbatasan

Repository ini dikembangkan untuk kepentingan akademik dan penelitian.

- Dataset mentah dan anotasi lengkap tidak disertakan dalam repository.
- Penggunaan dataset dan visualisasi mengikuti lisensi sumber.
- Bobot model tersedia melalui tautan eksternal.
- Model memiliki keterbatasan terkait class imbalance, objek kecil, variasi pewarnaan, dan sel yang saling bertumpuk.
- Generalisasi model terhadap dataset eksternal dan lingkungan klinis belum divalidasi.
- Log utama mencatat 30 run eksperimen. Kelengkapan riwayat run gagal masih memerlukan verifikasi.
- Penggunaan AI generatif dalam penyusunan kode dan dokumentasi harus dinyatakan pada laporan sesuai ketentuan tugas. Desain eksperimen, analisis hasil, dan interpretasi merupakan tanggung jawab tim penelitian.

**Model yang dikembangkan merupakan prototipe penelitian dan tidak ditujukan sebagai alat diagnosis medis maupun pengganti pemeriksaan laboratorium klinis.**

---

<p align="center">
  <b>Deep Learning for Image – Computer Vision Lanjutan</b><br>
  Sistem Informasi | Fakultas Teknik<br>
  Universitas Trunojoyo Madura
</p>

<p align="center">
  <sub>Developed by DLCVL Kelompok 4</sub>
</p>
