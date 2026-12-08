# Checkpoint model — arsip 504d

Bobot tidak disimpan di Git. R01 diambil dari DLCVL_M2, bukan bobot R01 yang lebih baru di M3. R03 dari DLCVL_M3. Keenam tautan di bawah cocok dengan metadata SHA-256 Drive yang diperiksa; file binari belum diunduh dan diinferensikan ulang.

| Run/seed | best.pt | SHA-256 arsip |
|---|---|---|
| R01_s42 | [Drive](https://drive.google.com/file/d/1k8QxTgrE-K5P11SYOyYzbOnL71Xcq8xk/view) | `c87c13092c9e0ccdf10d012c8f75bcc650ae12c0b0ca25bcaddfd8c0c1e2d051` |
| R01_s123 | [Drive](https://drive.google.com/file/d/10cJ319Oyq_AosRmuML3uWx6g3EP88wGR/view) | `2f7efdc7180d83f71d7ec3453cebec06227f5d9896156fdb464e7542cf2dc434` |
| R01_s2026 | [Drive](https://drive.google.com/file/d/1eCblozrcg6x_vhOEfYT777eilW9iK6cf/view) | `01b76c32882e6ae1eb4dab9ca8c711406d7e92d2fd5a33d4ad33fbb4253a337f` |
| R03_s42 | [Drive](https://drive.google.com/file/d/15iiLVv3RW3M8KRqAmGT_a1G2cpS4NAwR/view) | `f82e30d80cedc7515c3a99fc96a9f2379a6ec308a08a0daba3046c1c06cb5818` |
| R03_s123 | [Drive](https://drive.google.com/file/d/10XuF6wMNPrjEkY4HP5DuPrKeZUtyH2Sc/view) | `43bc7b21364d3b14f852e4cb063f266f17f7f87a83225e4586966711460d5b61` |
| R03_s2026 | [Drive](https://drive.google.com/file/d/1VkMKTegNzU5tbOwotXlxpLqmKRDNujLS/view) | `3599e6113110c010bfa8daaac153a1e6a76d664e77520d1a74cad53d4b06475b` |

Run lain tersedia di [DLCVL_M3/runs](https://drive.google.com/drive/folders/17Ap0_UvO9xZynNw8xVoMcgCaPDrxOlKe). Daftar SHA-256 seluruh 30 checkpoint ada pada `configs/protokol.json`; 24 checkpoint lainnya belum diverifikasi terhadap file aktual. Unduh `best.pt` sesuai layout asli: YOLO `runs/Rxx_sSEED/weights/best.pt`, Faster R-CNN `runs/Rxx_sSEED/best.pt`. Untuk reproduksi salin `results.csv` dan `meta.json` (bila ada) dari folder run terkait. Jangan gunakan `last.pt` sebagai pengganti.
