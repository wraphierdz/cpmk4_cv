# Image Inpainting · CPMK 4 Visi Komputer

**Wijdan Razefi Al Hawwari · 5054241044 · EA234503 · ITS**

[Notebook eksperimen dan demo](CPMK4_5054241044.ipynb) · [Notebook evaluasi](EVALUASI_5054241044.ipynb) · [Presentasi](presentasi/CPMK4_5054241044.pptx) · [PDF](presentasi/CPMK4_5054241044.pdf) · [Lampiran visual](hasil/perbandingan.pdf) · [Panduan video](DEMO.md)

Eksperimen mengukur kemampuan Telea, LaMa dan MI-GAN memulihkan piksel foto personal yang sengaja ditutup. Notebook utama berisi pemeriksaan data, pengunduhan model, eksperimen dan demo. Bagian survei, pengujian, lampiran dan presentasi berada di **EVALUASI_5054241044.ipynb**.

## Coba demo dari kernel baru

1. Buka folder repo di VS Code dengan ekstensi Python dan Jupyter. Buka [CPMK4_5054241044.ipynb](CPMK4_5054241044.ipynb) dan pilih interpreter `.venv` sebagai kernel. Untuk instalasi baru, ikuti bagian instalasi di bawah.
2. Di awal **sel kode paling bawah, Demonstrasi mandiri**, ubah `FOTO` ke path foto JPG, PNG atau HEIC. Biarkan `MASK = None` agar program membuat lubang persegi tengah. Contoh bawaan memakai foto pagar dari repo.
3. Tekan **Shift + Enter** di sel itu saja. Sel ini bisa dijalankan langsung sesudah *Restart Kernel*. Pengunduhan pertama memerlukan koneksi internet untuk LaMa dan MI-GAN. Telea bisa dicoba tanpa bobot.
4. Lihat perbandingan dan zoom di bawah sel. Folder `demo/` menyimpan mask, masukan berlubang, hasil tiap metode dalam ukuran asli dan `grid.png`. Kotak kuning hanya ada di grid. Semua piksel di luar mask dipertahankan.

Contoh pengaturan di awal sel demo

```python
FOTO = r"data/raw/03.jpeg"
MASK = None
LUAS = 25
RADIUS = 3
METODE = "semua"
BALIK_MASK = False
PERANGKAT = "auto"
```

| Variabel | Cara menggunakannya |
|---|---|
| `FOTO` | Path relatif dari root repo atau path absolut, misalnya `r"D:\Demo\foto.jpg"`. |
| `MASK` | Gunakan path mask grayscale, misalnya `r"D:\Demo\mask.png"`, bila lubang ditentukan sendiri. Ukuran setelah orientasi EXIF harus sama dengan foto. Area putih bernilai hilang. Gunakan PNG hitam-putih agar batas jelas. |
| `LUAS` | Persen luas bingkai untuk mask otomatis. Coba 10, 25 atau 40. Jika tidak muat pada foto panorama, kecilkan nilai atau berikan mask. |
| `RADIUS` | Radius tetangga Telea dalam piksel pada skala kerja. Coba 3 dan 9 lalu jalankan ulang sel untuk membandingkan. |
| `METODE` | Pilih `"semua"`, `"Telea"`, `"LaMa"` atau `"MI-GAN"`. |
| `BALIK_MASK` | Gunakan `True` bila area hitam pada mask eksternal yang ingin diisi. |
| `PERANGKAT` | Pilih `"auto"`, `"cuda"` atau `"cpu"`. Telea berjalan pada CPU. |

Demo memakai seluruh bingkai dengan padding simetris pada ukuran kerja 512 × 512. Eksperimen terkontrol memakai potongan tengah persegi. Untuk mereplikasi geometri eksperimen di demo, gunakan `FOTO = r"outputs/03_40/Acuan.png"` dan `MASK = r"outputs/03_40/mask.png"` setelah eksperimen berjalan.

## Instalasi baru

Python 3.12 diuji pada Windows. Jalankan di root repo dari PowerShell. Lewati pembuatan environment jika sudah memakai `.venv` yang disiapkan di laptop proyek.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyterlab
```

JupyterLab dapat digunakan sebagai alternatif VS Code. Di macOS atau Linux, gunakan `python3.12` untuk membuat environment dan `.venv/bin/python` untuk menjalankan modul. Jalankan kernel dengan direktori kerja di root repo. Model TorchScript dan SqueezeNet LPIPS disimpan di `weights/` setelah validasi SHA-256. Proyek menggunakan inferensi dengan bobot pralatih. Tidak ada pelatihan ulang yang membutuhkan checkpoint optimizer.

## Reproduksi semua hasil

Jalankan **Run All** pada notebook utama, kemudian notebook evaluasi. Keduanya dapat memakai kernel terpisah. Alternatifnya gunakan dua perintah berikut secara berurutan. Perintah ini memperbarui output notebook di tempat. Jika memakai terminal dengan environment aktif, ganti path interpreter dengan `python`.

```powershell
.\.venv\Scripts\python.exe -m nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=1800 CPMK4_5054241044.ipynb
.\.venv\Scripts\python.exe -m nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=1800 EVALUASI_5054241044.ipynb
```

Notebook menggantikan skrip terpisah dari versi awal. Brief menyebut perintah `python run_all.py` secara eksplisit. Versi notebook ini memakai perintah nbconvert di atas untuk tujuan reproduksi yang sama.

- D1 = 4 menentukan Track I, D2 = 4 memberi sisa 1 saat dibagi 3 sehingga dipilih model kedua MI-GAN, dan D3 = 0 menentukan tiga mask persegi. Model melihat salinan citra dengan lubang yang sudah dinolkan.
- Setelah orientasi EXIF dan pemotongan tengah 512², sisi persegi dihitung dengan `round(512 × √p)` untuk proporsi p. Hasilnya 162, 256, dan 324 px. Nilai luas aktual disertakan di CSV.
- Seed 1044. Tiap kasus menyimpan hasil dan penanda selesai di `outputs/<ID>_<persen>/`. Jika terputus, jalankan ulang dengan `ULANG = False`. Hanya hasil dengan input, konfigurasi dan checksum keluaran yang sesuai yang digunakan kembali. Atur `ULANG = True` di bagian Data Foto dan Bukti untuk mengambil waktu baru.
- Metrik PSNR memakai MSE RGB dan rentang 255. SSIM memakai peta per kanal dengan jendela 7 × 7. LPIPS memakai peta SqueezeNet spasial dengan RGB [−1, 1]. Rata-rata dihitung dalam mask dan di seluruh citra. Konteks di luar mask dapat berkontribusi pada jendela dan fitur dekat batas.
- Setiap foto memiliki bobot sama. Waktu per citra termasuk pemrosesan metode, transfer tensor dan penggabungan hasil setelah pemanasan. Pembacaan file dan evaluasi metrik dikecualikan. Perangkat tercatat di CSV. Waktu dapat bervariasi menurut perangkat dan beban kerja.
- Sel ekspor di notebook evaluasi menulis ulang PPTX dan PDF di `presentasi/`. Simpan salinan perubahan manual terlebih dahulu. Untuk ekspor PDF gunakan Microsoft PowerPoint desktop pada Windows atau LibreOffice pada sistem lain. Gunakan `EKSPOR_PDF = False` bila hanya membutuhkan PPTX.

## Data dan status pengumpulan

Sebanyak 15 pasang foto pribadi tersimpan di [data/raw](data/raw/). File bernomor merupakan acuan. File dengan akhiran `_nrp` merupakan bukti pendamping dan hanya dipakai untuk dokumentasi. Lihat [pemetaan berkas](data/pasangan.csv), [kolase](hasil/kolase.jpg) dan [inventaris EXIF](hasil/exif.csv). Semua salinan diperiksa terhadap sumber dengan SHA-256. ID 01 dan 02 berisi rumput dan kerikil. Pagar pada 03 melintasi mask besar. ID 12–15 memuat meja serta lemari dengan lampu ruangan dan flash.

**EXIF dan izin.** Ketiga puluh JPEG yang tersedia saat pengujian tidak memuat EXIF. Waktu foto di CSV dibiarkan kosong. Gunakan file asli dari kamera agar memenuhi ketentuan brief. Saat mengganti berkas, pertahankan pasangan ID, perbarui pemetaan sumber beserta hash, jalankan ulang notebook, dan cocokkan kembali lembar survei. Periksa keterbacaan NRP, tanggal, dan kebenaran lokasi. Konfirmasikan izin orang lain yang terlihat sebelum menyertakan pernyataan izin akhir dan membagikan repo.

| Hasil | Isi |
|---|---|
| [Data lengkap](hasil/metrik.csv) dan [rerata](hasil/ringkasan.csv) | 135 rekonstruksi utama, 15 foto × 3 luas mask × 3 metode |
| [Ablation](hasil/ablation.csv), [rerata](hasil/ablation_rerata.csv) dan [grafik](hasil/ablation.png) | 60 pengukuran Telea pada mask 25%, radius 1, 3, 5, 9. Pengukuran radius 3 digunakan kembali. |
| [Pasangan pencahayaan](hasil/pencahayaan.csv) | Pengamatan tambahan, rekonstruksi dinilai terhadap acuan dengan pencahayaan yang sama |
| [Lampiran](hasil/perbandingan.pdf) | 45 kombinasi foto dan mask, grid, zoom serta metrik mask |
| `outputs/` | PNG lengkap, cache, formulir, kunci pilihan dan rekap suara lokal |

## Survei dan penyelesaian slide

1. Gunakan minimal lima responden berbeda. Berikan satu file HTML berbeda dari `outputs/survei/` kepada masing-masing responden. File dapat dibuka offline di browser desktop. Jangan berikan `kunci.json`.
2. Setiap responden memilih satu hasil paling realistis untuk setiap soal. Urutan soal dan hasil diacak per ID. Terdapat 15 soal, masing-masing lima untuk setiap rasio. Minta responden menekan **Simpan jawaban CSV** di akhir.
3. Simpan CSV anonim di `data/suara/`. Di notebook evaluasi, jalankan kembali sel **Rekap suara** dan sel ekspor pada kernel yang sama, atau jalankan seluruh notebook evaluasi. Lima responden lengkap memberi 75 pilihan. Duplikasi ID, versi gambar berbeda dan jawaban tidak lengkap akan ditolak.
4. Simpan kunci dan CSV yang sesuai sebelum mengubah gambar. Jangan mencampur pilihan dari versi survei berbeda. Tidak ada suara yang dibuat otomatis.
5. Periksa tiga kandidat kasus di [analisis.json](analisis.json). Pemilihan awal memakai LPIPS mask terbesar untuk setiap metode secara berurutan dengan ID kasus berbeda. Konfirmasikan lewat gambar dan zoom. Tulis sendiri `penyebab`, `perbaikan`, serta penilaian `H1`, `H2`, dan `H3` sesuai brief. Jalankan ulang ekspor dan periksa 14 slide. Master memakai layout PPT kuliah 15 dan aset PDF CPMK4.
6. Tinjau [hipotesis](HIPOTESIS.md), [logbook](LOGBOOK.md), [deklarasi AI](AI_DECLARATION.md) dan [panduan demo](DEMO.md). Lengkapi pernyataan izin, progres minggu berikutnya, serta deklarasi sebelum pengumpulan. Serahkan tautan Git dan video maksimal 8 menit dengan wajah dan suara, PPTX dan PDF melalui myITS Classroom sebelum **23 Desember 2026 pukul 23.59 WIB**.

## Referensi

- Anny Yuniarti, EA234503 Visi Komputer, *Tugas CPMK 4* dan *Image Inpainting*, pertemuan 15.
- Telea (2004), [An Image Inpainting Technique Based on the Fast Marching Method](https://doi.org/10.1080/10867651.2004.10487596).
- Suvorov dkk. (2022), [LaMa](https://arxiv.org/abs/2109.07161) dan [implementasi resmi](https://github.com/advimman/lama).
- Sargsyan dkk. (2023), [MI-GAN](https://github.com/Picsart-AI-Research/MI-GAN) dan [paper ICCV](https://openaccess.thecvf.com/content/ICCV2023/papers/Sargsyan_MI-GAN_A_Simple_Baseline_for_Image_Inpainting_on_Mobile_Devices_ICCV_2023_paper.pdf).
- Zhang dkk. (2018), [LPIPS](https://github.com/richzhang/PerceptualSimilarity). Wang dkk. (2004), [SSIM](https://doi.org/10.1109/TIP.2003.819861).
- Model TorchScript dari [Sanster/models](https://github.com/Sanster/models/releases), mengikuti format inferensi [LaMa](https://github.com/Sanster/IOPaint/blob/main/iopaint/model/lama.py) dan [MI-GAN](https://github.com/Sanster/IOPaint/blob/main/iopaint/model/mi_gan.py) di IOPaint.
