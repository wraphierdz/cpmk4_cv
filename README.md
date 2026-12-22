# Image Inpainting · CPMK 4 Visi Komputer

**Wijdan Razefi Al Hawwari · 5054241044 · EA234503 · ITS**

[Notebook eksperimen dan demo](CPMK4_5054241044.ipynb) · [Presentasi](presentasi/CPMK4_5054241044_evaluasi.pptx) · [PDF](presentasi/CPMK4_5054241044_evaluasi.pdf) · [Lampiran visual](hasil/perbandingan.pdf) · [Panduan video](DEMO.md)

Eksperimen mengukur kemampuan Telea, LaMa dan MI-GAN memulihkan piksel foto personal yang sengaja ditutup. Notebook utama berisi pemeriksaan data, pengunduhan model, eksperimen, tabel hasil, visualisasi, kandidat kasus gagal dan demo. Survei dilakukan melalui Google Form. Presentasi tersedia sebagai PPTX dan PDF di presentasi/.

## Coba demo dari kernel baru

1. Buka folder repo di VS Code dengan ekstensi Python dan Jupyter. Buka [CPMK4_5054241044.ipynb](CPMK4_5054241044.ipynb) dan pilih interpreter `.venv` sebagai kernel. Untuk instalasi baru, ikuti bagian instalasi di bawah.
2. Di awal **sel kode paling bawah, Demonstrasi mandiri**, ubah `FOTO` ke path foto JPG, PNG atau HEIC. Biarkan `MASK = None` agar program membuat lubang persegi tengah. Contoh bawaan memakai foto pagar dari repo.
3. Tekan **Shift + Enter** di sel itu saja. Sel ini bisa dijalankan langsung sesudah *Restart Kernel*. Pengunduhan pertama memerlukan koneksi internet untuk LaMa dan MI-GAN. Telea bisa dicoba tanpa weight.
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

Jalankan satu perintah dari root repo sesuai brief halaman 14.

```powershell
python run_all.py
```

Skrip menjalankan notebook utama, memakai Python dari .venv bila tersedia. Salinan notebook yang sudah dijalankan disimpan di outputs/notebooks/. Kode notebook sumber tetap menjadi tempat mengedit logika eksperimen. Jika proses gagal, skrip berhenti dengan status gagal dan menyimpan output sel untuk pemeriksaan. Jalankan kembali perintah yang sama untuk memakai hasil kasus yang sudah selesai dan cocok dengan cache.

Alternatif interaktifnya, jalankan **Run All** pada notebook utama. Unduhan model pertama membutuhkan internet.

- D1 = 4 menentukan Track I, D2 = 4 memberi sisa 1 saat dibagi 3 sehingga dipilih model kedua MI-GAN, dan D3 = 0 menentukan tiga mask persegi. Model melihat salinan citra dengan lubang yang sudah dinolkan.
- Setelah orientasi EXIF dan pemotongan tengah 512², sisi persegi dihitung dengan `round(512 × √p)` untuk proporsi p. Hasilnya 162, 256, dan 324 px. Nilai luas aktual disertakan di CSV.
- Seed 1044. Tiap kasus menyimpan hasil dan penanda selesai di `outputs/<ID>_<persen>/`. Jika terputus, jalankan ulang dengan `ULANG = False`. Hanya hasil dengan input, konfigurasi dan checksum keluaran yang sesuai yang digunakan kembali. Atur `ULANG = True` di bagian Data Foto dan Bukti untuk mengambil waktu baru.
- Metrik PSNR memakai MSE RGB dan rentang 255. SSIM memakai peta per kanal dengan jendela 7 × 7. LPIPS memakai peta SqueezeNet spasial dengan RGB [−1, 1]. Rata-rata dihitung dalam mask dan di seluruh citra. Konteks di luar mask dapat berkontribusi pada jendela dan fitur dekat batas.
- Setiap foto memiliki bobot sama. Waktu per citra termasuk pemrosesan metode, transfer tensor dan penggabungan hasil setelah pemanasan. Pembacaan file dan evaluasi metrik dikecualikan. Perangkat tercatat di CSV. Waktu dapat bervariasi menurut perangkat dan beban kerja.

## Data dan status pengumpulan

Sebanyak 15 pasang foto pribadi tersimpan di [data/raw](data/raw/). File bernomor merupakan acuan. File dengan akhiran `_nrp` merupakan bukti pendamping dan hanya dipakai untuk dokumentasi. Lihat [pemetaan berkas](data/pasangan.csv), [kolase](hasil/kolase.jpg) dan [inventaris EXIF](hasil/exif.csv). Semua salinan diperiksa terhadap sumber dengan SHA-256. ID 01 dan 02 berisi rumput dan kerikil. Pagar pada 03 melintasi mask besar. ID 12–15 memuat meja serta lemari dengan lampu ruangan dan flash.

**Pemotretan dan izin.** Foto diambil sendiri menggunakan kamera HP Infinix Note 40. Berkas yang tersedia digunakan untuk eksperimen. Tindak lanjut izin foto tidak diperlukan menurut konfirmasi pengguna.

| Hasil | Isi |
|---|---|
| [Data lengkap](hasil/metrik.csv) dan [rerata](hasil/ringkasan.csv) | 135 rekonstruksi utama, 15 foto × 3 luas mask × 3 metode |
| [Ablation](hasil/ablation.csv), [rerata](hasil/ablation_rerata.csv) dan [grafik](hasil/ablation.png) | 60 pengukuran Telea pada mask 25%, radius 1, 3, 5, 9. Pengukuran radius 3 digunakan kembali. |
| [Pasangan pencahayaan](hasil/pencahayaan.csv) | Pengamatan tambahan, rekonstruksi dinilai terhadap acuan dengan pencahayaan yang sama |
| [Lampiran](hasil/perbandingan.pdf) | 45 kombinasi foto dan mask, grid, zoom serta metrik mask |
| `outputs/` | PNG lengkap, grid dan cache eksperimen |

## Kandidat kasus gagal dan hipotesis

Notebook menampilkan grafik PSNR, SSIM dan LPIPS pada wilayah mask serta seluruh citra, berikut interpretasinya. Gambar grafik tersedia di [hasil/evaluasi_metrik.png](hasil/evaluasi_metrik.png).

Bagian **Tiga kasus dengan metrik terburuk** memilih PSNR minimum, SSIM minimum, dan LPIPS maksimum pada wilayah mask dari seluruh 135 rekonstruksi utama. Notebook menampilkan identitas foto, metode, ukuran mask, gambar/zoom, serta selisih nilai terhadap rata-rata global (135 hasil) dan kelompok metode-mask yang sama (15 foto). Bukti angka tersimpan di [hasil/kasus_terburuk.csv](hasil/kasus_terburuk.csv). Penyebab dan usulan perbaikan hanya ada di presentasi. Tidak ada ketergantungan analisis.json.

Slide 10 memuat draf keputusan dan alasan untuk tiga bagian hipotesis pada HIPOTESIS.md. Slide 11–12 memuat draf analisis kasus gagal. Semua merupakan bahan pertimbangan AI untuk ditinjau dan ditulis ulang mahasiswa sesuai brief halaman 16; HIPOTESIS.md tidak diubah.

## Survei Google Form

Survei menanyakan hasil inpainting mana yang paling realistis. Brief halaman 14 meminta sedikitnya lima responden, urutan diacak, dan jumlah suara dilaporkan. Buat soal dengan tiga gambar hasil metode yang diberi label A/B/C, lalu simpan pemetaan label ke metode untuk tiap soal. Mengacak urutan soal saja belum mengacak posisi ketiga metode.

Hasil Google Form tersedia di survei/hasil/Hasil_Survey_Inpainting.csv. Sepuluh respons lengkap menghasilkan 150 pilihan. Berdasarkan kunci nomor soal, LaMa mendapat 93 suara (62,0%), MI-GAN 56 (37,3%), dan Telea 1 (0,7%). Rekap ini mengasumsikan urutan gambar Google Form sesuai kunci pemetaan. Setiap baris dianggap satu responden.

Bagian **Hasil survei Google Form** pada notebook menampilkan tabel, grafik total suara, serta grafik batang bertumpuk per soal dan per rasio mask. Grafik disematkan sebagai PNG agar terlihat tanpa dukungan backend interaktif. Data terpetakan tersimpan di survei/hasil/jawaban_terpetakan.csv. Foto acuan terlihat pada soal, sehingga pilihan dapat dipengaruhi kemiripan hasil dengan acuan. Respons berulang dari orang yang sama bukan pengamatan independen. Foto tiap rasio berbeda, sehingga grafik tidak mengisolasi pengaruh ukuran mask saja. Tidak ada pemilihan kasus gagal berdasarkan survei.

## Presentasi dan pengumpulan

PPTX dan PDF jadi tersedia di presentasi/. Slide survei sudah diperbarui. Grafik, draf perbandingan hipotesis dan kasus gagal sudah ditambahkan; penilaian akhir mahasiswa masih diperlukan. Versi terbaru memakai akhiran _evaluasi karena file PPT lama sedang terkunci saat pembaruan. Lihat [daftar yang belum selesai](BELUM_SELESAI.md). Notebook tidak membuat ulang presentasi. Lampiran hasil/perbandingan.pdf juga tersedia sebagai berkas jadi. Tabel eksperimen dan PNG sumber dapat dibuat ulang melalui python run_all.py.

Tinjau logbook, deklarasi AI dan panduan DEMO.md. Kumpulkan tautan Git, video maksimal 8 menit dengan wajah dan suara, PPTX serta PDF melalui myITS Classroom sebelum **23 Desember 2026 pukul 23.59 WIB**.

## Referensi

- Anny Yuniarti, EA234503 Visi Komputer, *Tugas CPMK 4* dan *Image Inpainting*, pertemuan 15.
- Telea (2004), [An Image Inpainting Technique Based on the Fast Marching Method](https://doi.org/10.1080/10867651.2004.10487596).
- Suvorov dkk. (2022), [LaMa](https://arxiv.org/abs/2109.07161) dan [implementasi resmi](https://github.com/advimman/lama).
- Sargsyan dkk. (2023), [MI-GAN](https://github.com/Picsart-AI-Research/MI-GAN) dan [paper ICCV](https://openaccess.thecvf.com/content/ICCV2023/papers/Sargsyan_MI-GAN_A_Simple_Baseline_for_Image_Inpainting_on_Mobile_Devices_ICCV_2023_paper.pdf).
- Zhang dkk. (2018), [LPIPS](https://github.com/richzhang/PerceptualSimilarity). Wang dkk. (2004), [SSIM](https://doi.org/10.1109/TIP.2003.819861).
- Model TorchScript dari [Sanster/models](https://github.com/Sanster/models/releases), mengikuti format inferensi [LaMa](https://github.com/Sanster/IOPaint/blob/main/iopaint/model/lama.py) dan [MI-GAN](https://github.com/Sanster/IOPaint/blob/main/iopaint/model/mi_gan.py) di IOPaint.
