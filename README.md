# TXL-PBC — YOLOv8 vs Faster R-CNN

DLCVL Kelompok 4 | Studi trade-off akurasi–latensi deteksi dan penghitungan WBC, RBC, platelet pada sumber daya terbatas. Prototipe akademik, bukan alat diagnosis.

## Dataset dan protokol

Sumber resmi: [TXL-PBC Dataset](https://github.com/lugan113/TXL-PBC_Dataset), Gan, Li & Wang (2024), [arXiv:2407.13214](https://arxiv.org/abs/2407.13214). Patuhi lisensi sumber. Dataset tidak disebarkan ulang di sini. EDA proyek mencatat 1.260 citra, 18.143 anotasi mentah, dan 18.096 anotasi setelah menghapus 47 baris label identik. Kelas WBC (0): 1.291 (7,1%); RBC (1): 16.262 (89,9%); platelet (2): 543 (3,0%). Sebanyak 43,6% kotak platelet berluas <32² piksel. Split resmi 882/252/126; audit mengeluarkan 15 citra validasi dan 7 citra uji (237/119). M1 sempat mencatat 236 validasi bersih; perbedaan satu citra perlu dijelaskan dalam laporan, tanpa menebak penyebab. Seed: 42, 123, 2026.

## Versi yang dipakai

Arsip evaluasi `504d084b463363e74e65`. Tabel dan grafik adalah file asli, bukan hasil training baru. SHA-256 dataset lokal dan lima manifest split cocok dengan protokol. R01 menggunakan checkpoint M2 yang cocok dengan protokol 504d; jangan memakai checkpoint R01 M3 versi 6124. R03 juga cocok melalui metadata Drive. Checkpoint lain harus diverifikasi ketika diunduh. `logs/log_run.csv` adalah log bersih 30 run utama; riwayat run gagal belum dipastikan. `logs/results.csv` berisi 60 baris evaluasi (30 run × uji penuh dan bersih), dengan format metrik asli. `configs/run_configs.json` adalah resep dari kode notebook S03–S04, bukan verifikasi args aktual setiap checkpoint.

## Struktur

- `notebooks/`: salinan revisi S00–E10 tanpa output gambar; proteksi hash E00.
- `docs/`: proposal M1, laporan kemajuan M2, draf laporan M3, dan catatan sinkronisasi.
- `splits/`: lima manifest asli (path absolut Colab sengaja dipertahankan agar hash identik).
- `configs/`: protokol arsip, resep run dan lingkungan.
- `logs/`: log run dan hasil per seed.
- `audit/`: audit duplikat antarcitra dan review manual.
- `results/`: tabel evaluasi, grafik agregat dan rujukan bukti visual di Drive.
- `weights/`: tautan checkpoint dan checksum.
- `scripts/`: skrip unduh/validasi dataset resmi.

## Reproduksi yang terkontrol

1. Gunakan Google Colab GPU T4 jika tersedia. `pip install -r requirements.txt`; untuk kecocokan lingkungan rujuk `configs/environment.json` dan `requirements-lock.txt` (ekspor Colab, bukan lock lintas platform yang dijamin bisa diinstal).
2. Unduh ZIP asli dari sumber resmi sesuai lisensi; gunakan `python scripts/download_dataset.py --archive PATH_ZIP --output-dir data/TXL-PBC` untuk validasi lokal. Skrip juga dapat mengunduh sumber via Git jika `--archive` dihilangkan. Untuk mereproduksi arsip, ZIP harus cocok dengan checksum `configs/protokol.json`.
3. Di Drive milik sendiri, buat `MyDrive/DLCVL_M2/` berisi ZIP asli dengan nama `TXL-PBC_Dataset-master.zip`, lima berkas `splits/` serta arsip `runs/` R01 dari M2. Buat `MyDrive/DLCVL_M3/runs/` berisi run lain (lihat `weights/README.md`). Sertakan log epoch dan meta asli, jangan ubah sumber.
4. Buka `notebooks/DLCVL_Kelompok_4.ipynb`. Jalankan S00, S01, S02, S03, S04, E00 saja terlebih dahulu. Lewati P01/P02 dan sel diagnostik ad hoc. Jangan Run All; `BUILD_SPLITS=False`, `TRAIN_MISSING=False`. E00 akan menolak ZIP, split, atau checkpoint yang tidak cocok. Output ditulis ke ronde terpisah `reproduksi_504d`. Token komputasi bisa berbeda jika versi perangkat lunak/hardware berbeda.
5. Untuk pemeriksaan reproduksi, tetapkan konfigurasi dari validasi sebelum pengujian; E01 mengunci threshold, E02 seleksi berdasarkan validasi, E03–E07 mengevaluasi konfigurasi yang sudah tetap. Tidak melakukan tuning di data uji. E08/CAM/E09/E10 adalah analisis/ekspor lanjutan; review manual asli tidak boleh diganti dengan tebakan. Jangan menimpa arsip 504d. Uji inferensi end-to-end belum dilakukan saat penyiapan paket ini.

## Batasan publikasi

Tidak menyertakan dataset, label mentah, salinan COCO, file crop galeri terpisah, citra sumber mentah, cache prediksi biner, atau bobot. Bukti visual dirujuk pada Drive dan digunakan sesuai ketentuan sumber. Draf M3 Kelompok 4 disertakan sebagai dokumen penelitian (visualisasi di dalam laporan tunduk pada lisensi sumber), tetapi angka latensi pada draf berbeda dari CSV arsip; lihat `docs/README.md`. Lembar kontribusi bertanda tangan masih harus diserahkan. Sesuai kisi-kisi 6.2, dokumentasikan penggunaan AI di akhir laporan; rancangan eksperimen, analisis hasil dan interpretasi merupakan tanggung jawab tim. Jangan mengklaim hasil baru atau reproduksi berhasil tanpa pengujian.
