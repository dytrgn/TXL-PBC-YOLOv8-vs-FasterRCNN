# Model card • TXL-PBC, Kelompok 4

Run terpilih R01 (YOLOv8n 640 geometris (kontrol)). mAP validasi 84.88 ± 0.44 poin; latensi CPU median 110.7 ms, p95 164.7 ms.

Deteksi dan hitung RBC, WBC, dan platelet untuk eksperimen akademik.

Seleksi pada 237 citra validasi bersih, mAP rerata tiga seed tertinggi dengan median CPU <200 ms.

Jumlah citra train/val/test: 882/252/126. Jumlah baris label identik yang dihapus: 47, termasuk 13 di uji. Perbandingan dengan publikasi yang memakai label asli perlu menyebut perbedaan ini.

Resep pelatihan: LR YOLO dipilih pada M1; LR Faster R-CNN tetap 0,0002. Mosaic YOLO mati, maksimum 50 epoch. Kesimpulan antararsitektur terbatas pada resep dan perangkat yang diuji.

Variasi latensi mencakup kondisi VM saat pengukuran. GFLOPs hanya operator yang dihitung oleh FlopCounterMode pada input persegi.

EigenCAM R01 menggambarkan proyeksi aktivasi pada contoh hitungan. Tanda SVD ambigu, citra di-resize persegi. Contoh pilihan ini tidak mengukur ketepatan lokalisasi atau mekanisme kausal.

Galeri R01 memakai kategori heuristik. Kategori tepi buram memakai kuartil bawah variasi Laplacian GT. Kasus dengan anotasi meragukan memerlukan telaah manual sebelum menyimpulkan sebab.

Label klaster warna menggambarkan EDA dataset. Kelompok ukuran berisi satu citra hanya bersifat ilustratif.

Perangkat ini merupakan prototipe riset. Validasi klinis dan generalisasi di luar TXL-PBC belum dilakukan.

Uji penuh: mAP 86.45 ± 0.31 poin; MAE RBC 1.22, MAPE platelet 9.31% pada 34 citra GT positif.

Uji bersih: mAP 86.54 ± 0.33 poin; MAE RBC 1.20, MAPE platelet 9.60% pada 33 citra GT positif.

Uji penuh, klaster K0 (n=57): mAP R01 − R03 -14.41 poin.

Uji penuh, klaster K1 (n=50): mAP R01 − R03 +2.65 poin.

Uji penuh, klaster K2 (n=19): mAP R01 − R03 +4.94 poin.

Uji penuh, ukuran 256x256 (n=14): mAP R01 − R03 -0.10 poin.

Uji penuh, ukuran 360x363 (n=49): mAP R01 − R03 +2.58 poin.

Uji penuh, ukuran 366x369 (n=1): mAP R01 − R03 +5.68 poin.

Uji penuh, ukuran 575x575 (n=44): mAP R01 − R03 -14.21 poin.

Uji penuh, ukuran 640x480 (n=18): mAP R01 − R03 +5.19 poin.

Review manual galeri R01: 100/100 kasus terisi.

Kategori pada kasus ditinjau: {'Sel terpotong di tepi gambar (border/edge truncation)': 48, 'Sel terpotong berat di sudut/tepi gambar (severe border/corner truncation)': 17, 'Sel terpotong di tepi gambar & tumpang tindih (border truncation & overlapping)': 8, 'Sel terpotong di tepi gambar, buram/pucat & artefak (border truncation, blurry/pale & artifact)': 6, 'Sel terpotong di tepi gambar & pewarnaan pucat (border truncation & pale/low-contrast staining)': 5, 'Sel terpotong berat di sudut/tepi gambar & tumpang tindih (severe border/corner truncation & overlapping)': 3, 'Sel tumpang tindih / menumpuk (overlapping/clumped cells)': 3, 'Objek kecil (platelet) buram & kontras rendah (small object/platelet, blurry & low-contrast)': 2, 'Setengah bagian atas sel eritrosit (RBC) berwarna ungu dengan central pallor samar yang bagian bawahnya terpotong batas bawah gambar, serta sudut kiri-atas kotaknya sedikit mencakup pinggiran sel RBC lain di sebelah kiri.': 1, 'Sel pucat/kontras rendah, buram & artefak (pale/low-contrast, blurry & artifact)': 1, 'Potongan sebagian sel eritrosit (RBC) berwarna merah muda keunguan di sudut kiri-bawah gambar yang sisi kiri dan bawahnya terpotong batas gambar, tampak agak buram tanpa central pallor yang jelas, serta berdekatan dengan tepi sel RBC lain di bagian kanan-atas kotak.': 1, 'Sel tumpang tindih, buram & artefak di tepi gambar (overlapping, blurry/artifact & border)': 1, 'Sel terpotong di tepi gambar & bentuk terdeformasi (border truncation & deformed cell)': 1, 'Artefak / debris sel / sel rusak di tepi gambar (debris/smudge artifact & border truncation)': 1, 'objek terpotong di tepi citra': 1, 'Artefak / sitoplasma WBC / deteksi parsial (WBC cytoplasm / partial detection)': 1}


## Perbandingan uji bersih (119 citra; seed 42, 123, 2026)

Sumber: `results/hasil/tabel_utama_uji_bersih.csv`. AP dan MAPE dalam poin persentase, MAE dalam sel/citra; rerata ± SD.

| Metrik | R01 YOLOv8n | R03 Faster R-CNN MobileNetV3-FPN |
|---|---|---|
| mAP | 86.541 ± 0.331 | 82.931 ± 0.192 |
| mAP50 | 98.576 ± 0.172 | 98.746 ± 0.045 |
| AP_WBC | 88.069 ± 0.611 | 86.12 ± 0.269 |
| AP_RBC | 89.044 ± 0.16 | 86.934 ± 0.164 |
| AP_platelet | 82.51 ± 0.309 | 75.739 ± 0.429 |
| AP_small | 81.439 ± 0.601 | 76.974 ± 0.789 |
| MAE_RBC | 1.202 ± 0.037 | 1.081 ± 0.013 |
| MAPE_platelet | 9.596 ± 0.875 | 17.172 ± 1.157 |

Distribusi kelas tidak seimbang; platelet merupakan kelas minoritas dan sering berupa objek kecil. Tidak boleh dipakai sebagai alat diagnosis, pengganti pemeriksaan ahli, atau di luar domain yang belum divalidasi.

Arsip 504d; tidak ada inferensi baru dalam penyiapan paket.
