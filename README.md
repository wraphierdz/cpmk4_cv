# CPMK 4 Visi Komputer · Image Inpainting

**Wijdan Razefi Al Hawwari · 5054241044 · EA234503 · ITS**

Tujuan eksperimen adalah memulihkan bagian foto yang sengaja dihilangkan, lalu mengukur kemiripan dengan foto asli dan meminta responden memilih hasil yang paling realistis.

| Digit | Aturan | Implementasi |
|---|---|---|
| D1 = 4 | Genap, Track I | OpenCV Telea dan Big-LaMa pralatih |
| D2 = 4 | 4 mod 3 = 1 | Model deep inpainting kedua, MI-GAN pralatih |
| D3 = 0 | 0 mod 3 = 0 | Mask persegi dengan luas 10%, 25% dan 40% |

**Status awal** — kode diuji secara teknis. Data personal, penilaian responden, hasil eksperimen, analisis mandiri dan video belum tersedia. Draf [PPTX](presentasi/CPMK4_5054241044.pptx) dan [PDF](presentasi/CPMK4_5054241044.pdf) berisi 14 slide.

## 1. Siapkan foto dan izin

Baca [panduan foto](FOTO.md). Ambil minimal 10 foto utuh dan 10 frame bukti berisi kertas NRP serta tanggal. Simpan file asli dan EXIF di `data/raw/`. Gunakan `01.jpg` dan `01_nrp.jpg` sampai `10.jpg` dan `10_nrp.jpg`. File eksternal berawalan `ext_` diabaikan. Data wajib harus dipotret sendiri. Pastikan foto 01 dan 02 bertekstur, serta foto 03 memuat garis atau tepi yang melintasi tengah.

**Pernyataan izin foto** — belum ada foto personal di repo saat draf dibuat. Setelah memeriksa semua foto dan frame, ganti paragraf ini dengan pernyataan yang benar tentang kepemilikan foto, keberadaan orang lain serta izin untuk penggunaan dan pembagian foto. Jika ada orang tanpa izin, ambil ulang fotonya. Periksa akses repo sebelum menyertakan EXIF dan NRP.

## 2. Siapkan Python 3.12

Di laptop tempat proyek ini disiapkan, dependensi tambahan tersedia di `.venv`. Environment lokal memakai PyTorch CUDA dan OpenCV yang sudah terpasang di komputer. Gunakan PowerShell di direktori repo.

```powershell
.\.venv\Scripts\Activate.ps1
python run_all.py --check
```

Jika aktivasi dibatasi, ganti `python` pada setiap perintah dengan `.\.venv\Scripts\python.exe`. Untuk instalasi baru gunakan environment terpisah dan perintah berikut.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python download_models.py
python -m unittest -v
```

Unduhan pertama membutuhkan internet. Direktori `weights/` menyimpan dua model TorchScript dan SqueezeNet untuk LPIPS. SHA-256 diperiksa sebelum pemuatan. Instalasi CPU memadai. Opsi `--device auto` memilih CUDA bila PyTorch mendukungnya. Gunakan `--device cpu` untuk menjalankan seluruh metode di CPU.

## 3. Reproduksi eksperimen

Setelah pasangan foto lengkap, jalankan satu perintah berikut untuk menghasilkan semua tabel dan gambar eksperimen.

```powershell
python run_all.py
```

- Program memeriksa pasangan dan tanggal EXIF, menyesuaikan orientasi, memotong persegi tengah dan mengubah ukurannya ke 512 × 512. Hanya salinan yang diproses. Hasil tahap ini menjadi acuan.
- Mask persegi terpusat memakai sisi `round(512 × √p)` untuk proporsi luas p. Sisi 162, 256, 324 piksel. Semua metode menerima mask identik. Area di dalam mask dinolkan sebelum pemrosesan dan piksel asli di luar mask dipertahankan.
- Telea menggunakan radius utama 3 px. Ablation pada mask 25% menguji 1, 3, 5 dan 9 px dengan memakai ulang pengukuran radius utama. Sepuluh foto menghasilkan 90 baris utama dan 40 baris ablation.
- PSNR memakai MSE RGB dengan rentang 255. SSIM memakai peta kesamaan per kanal dengan jendela 7 × 7. LPIPS memakai peta spasial SqueezeNet pada input RGB [−1, 1]. Rata-rata peta dihitung pada piksel mask dan seluruh citra, termasuk batas. Jendela SSIM dan fitur LPIPS dapat memakai konteks di luar mask. PSNR dan SSIM lebih tinggi lebih baik, LPIPS lebih rendah lebih baik.
- Waktu mencakup pemrosesan metode, transfer tensor dan penyatuan hasil setelah pemanasan, di luar pembacaan berkas, pembuatan mask dan penghitungan metrik. Waktu CPU dan GPU dicatat bersama perangkat. Jangan menganggap perbedaan lintas perangkat sebagai pengaruh arsitektur saja.
- Seed 1044. Ringkasan menggunakan rerata aritmetika per foto. Waktu akan bervariasi. Perangkat atau versi pustaka berbeda dapat mengubah prediksi sedikit.

| Lokasi di `outputs/` | Isi |
|---|---|
| `exif.csv`, `kolase_1.jpg` | Inventaris, hash dan bukti pasangan A/B |
| `03_40/` dan folder serupa | Acuan, masukan, mask, masing-masing hasil dan `grid.png` dengan zoom batas |
| `metrik.csv`, `ringkasan.csv` | Enam metrik, waktu dan perangkat per citra serta rerata |
| `ablation.csv`, `ablation_rerata.csv`, `ablation.png` | Pengaruh radius pada ketiga metrik mask |
| `survei/R01.html` sampai `R05.html` | Halaman penilaian tanpa nama metode |
| `kunci.json`, `suara.json` | Urutan metode dan jumlah suara |

## 4. Kumpulkan pendapat minimal lima orang

Minta setiap responden berbeda membuka **satu** file HTML berbeda di browser. Halaman dapat dijalankan secara lokal. Responden memilih satu gambar paling realistis per soal dan menekan Simpan jawaban CSV. Hanya hasil rekonstruksi yang ditampilkan. Jangan bagikan kunci. Urutan metode dan urutan soal diacak per responden. Setiap foto muncul sekali dengan rasio bergilir 10%, 25%, 40%. Untuk lebih dari lima responden tentukan jumlahnya sejak awal dengan `python run_all.py --responden 7`, misalnya.

Simpan CSV anonim yang diunduh di `data/suara/` lalu jalankan perintah berikut.

```powershell
python run_all.py --rekap
```

Lima responden × sepuluh soal menghasilkan 50 pilihan. Kode mendeteksi ID ganda, jawaban tidak lengkap dan perubahan versi gambar. Selesaikan survei pada hasil inferensi yang sama. Jika mengganti data atau model, pisahkan suara lama dan ulangi survei. Simpan hasil survei dan kuncinya sebagai arsip lokal sebelum menjalankan ulang pada perangkat lain.

## 5. Lengkapi presentasi

Lengkapi [analisis.json](analisis.json) dengan tulisan sendiri. Pertahankan tanda kutip dan struktur JSON.

| Kolom | Isi |
|---|---|
| `data`, `contoh` | Deskripsi singkat kondisi sulit dan ID grid, misalnya `03_40` |
| `ablation` | Interpretasi pribadi berdasarkan grafik |
| `H1`, `H2`, `H3` | Putusan, bukti numerik dan alasan untuk setiap [hipotesis](HIPOTESIS.md). H2 memakai rata-rata foto 01 dan 02 dari metrik.csv. |
| `kasus` | Tiga ID kasus berbeda yang benar-benar teramati, metode, penyebab berdasarkan teori dan perbaikan. Lihat grid dan zoom sebelum memilih. |
| `revisi_ai`, `kesimpulan` | Verifikasi dan revisi nyata, lalu simpulan berdasar data |

Brief meminta mahasiswa menulis sendiri analisis kegagalan serta perbandingan hipotesis dengan hasil. Jangan gunakan AI untuk kedua bagian tersebut. Gunakan kalimat ringkas agar muat di slide dan periksa hasil ekspor.

```powershell
python presentasi.py
```

Perintah ini **menimpa** PPTX dan PDF bernama `CPMK4_5054241044` di `presentasi/`. Simpan perubahan manual terpisah. Generator memakai master layout ITS Informatika dari materi 15 dan aset halaman 1, 6, 25 PDF brief sesuai arahan. File `IF_PPT_Template_1` terpisah tidak disertakan. Ekspor PDF memakai PowerPoint desktop di Windows atau LibreOffice di sistem lain. Gunakan `--pptx-only` bila diperlukan. Pastikan semua slide berisi data yang tepat sebelum menyerahkan.

## 6. Demo dan pengumpulan

```powershell
python run_all.py --image "foto_dosen.jpg" --mask "mask_dosen.png" --radius 3
python run_all.py --image "foto_dosen.jpg" --mask "mask_dosen.png" --method Telea --radius 9
```

Putih menandai area hilang. Pakai `--invert` jika terbalik. Resolusi foto dan mask harus sama. Mode demo menerima bentuk mask bebas, mempertahankan rasio sisi dengan padding 512² dan mengembalikan resolusi asli. Hasil tersimpan di `demo/`. Lihat [latihan demo dan video](DEMO.md). Demo langsung berbobot 50%.

- [ ] Foto asli, pasangan bukti, izin, dan akses repo untuk dosen sudah dicek.
- [ ] Riwayat [hipotesis](HIPOTESIS.md), [logbook minggu 16](LOGBOOK.md) dan [deklarasi AI](AI_DECLARATION.md) lengkap dengan revisi pribadi.
- [ ] Semua metrik, lima responden atau lebih, tiga kasus gagal, ablation dan pembahasan mandiri masuk slide.
- [ ] Video maksimal 8 menit menampilkan wajah, suara, rekaman layar dan uraian satu fungsi inti baris per baris.
- [ ] Periksa [repo Git](https://github.com/wraphierdz/cpmk4_cv) setelah push, tautan video, PPTX dan PDF. Kumpulkan di myITS Classroom paling lambat **23 Desember 2026 pukul 23.59 WIB**.

## Referensi

- Anny Yuniarti, EA234503 Visi Komputer, *Tugas CPMK 4* dan *Image Inpainting*, pertemuan 15.
- Telea (2004), [An Image Inpainting Technique Based on the Fast Marching Method](https://doi.org/10.1080/10867651.2004.10487596).
- Suvorov dkk. (2022), [LaMa](https://arxiv.org/abs/2109.07161) dan [implementasi resmi](https://github.com/advimman/lama).
- Sargsyan dkk. (2023), [MI-GAN](https://github.com/Picsart-AI-Research/MI-GAN) dan [paper ICCV](https://openaccess.thecvf.com/content/ICCV2023/papers/Sargsyan_MI-GAN_A_Simple_Baseline_for_Image_Inpainting_on_Mobile_Devices_ICCV_2023_paper.pdf).
- Zhang dkk. (2018), [LPIPS](https://github.com/richzhang/PerceptualSimilarity). Wang dkk. (2004), [SSIM](https://doi.org/10.1109/TIP.2003.819861).
- Model TorchScript dari [Sanster/models](https://github.com/Sanster/models/releases), mengikuti format inferensi [LaMa](https://github.com/Sanster/IOPaint/blob/main/iopaint/model/lama.py) dan [MI-GAN](https://github.com/Sanster/IOPaint/blob/main/iopaint/model/mi_gan.py) di IOPaint.
