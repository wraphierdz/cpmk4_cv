# Latihan demo dan video

## Live demo sekitar 4 menit, dilanjutkan tanya jawab sekitar 6 menit

Siapkan virtual environment, bobot lokal, dan terminal di root repo. Gunakan foto latihan dari hasil eksperimen. Pada asesmen, ganti kedua path dengan file dosen. Tidak ada ketergantungan ke data/raw untuk mode ini.

```powershell
python download_models.py
python run_all.py --image "outputs/03_40/Acuan.png" --mask "outputs/03_40/mask.png" --radius 3
python run_all.py --image "outputs/03_40/Acuan.png" --mask "outputs/03_40/mask.png" --method Telea --radius 9
```

1. Sebutkan konvensi mask. Putih atau nilai abu-abu di atas 127 berarti hilang. Bila hitam yang hilang, tambahkan `--invert`. Jika file dosen sudah berlubang, tetap gunakan file itu dan mask-nya. Tidak ada klaim skor tanpa acuan utuh.
2. Buka `grid.png` di path yang dicetak. Tunjukkan masukan, hasil dan zoom. Jelaskan bahwa detail hasil prediksi belum tentu sama dengan kenyataan.
3. Sebelum mengubah radius, jelaskan prediksi. Radius lebih besar memberi Telea lebih banyak tetangga dan dapat memperhalus variasi lokal serta menambah waktu. Pengaruh sebenarnya perlu dilihat pada input tersebut. Radius ini hanya milik Telea.
4. Bandingkan dua grid. Gunakan `--device cpu` bila CUDA tidak tersedia. Jangan bandingkan waktu awal demo dengan tabel utama karena demo tidak melakukan pemanasan model.

## Fungsi inti untuk dijelaskan baris demi baris

Buka `square_mask` di `inpainting.py` dan tunjukkan cara kerjanya sambil menjalankan contoh.

| Langkah | Penjelasan |
|---|---|
| Hitung `side` | Luas persegi adalah sisi kuadrat. Untuk menutup 25% foto 512², panjang sisi harus 512 × √0,25 = 256 px. |
| Periksa `side` | Lubang harus menyisakan konteks dan tidak boleh kosong. |
| Hitung `start` | Bagi dua selisih ukuran foto dan sisi mask. Untuk 25%, titik awalnya 128. |
| Buat array | Boolean False menandai semua piksel yang diketahui. |
| Isi irisan | Baris dan kolom 128 sampai 383 diubah menjadi True sehingga ada 65.536 piksel hilang. |
| Kembalikan mask | `Pipeline.run` mengosongkan piksel tersebut sebelum inferensi, lalu mengambil prediksi hanya di posisi True. |

## Materi tanya jawab

- Telea menjalarkan isian dari batas ke dalam memakai fast marching dan informasi tetangga lokal. LaMa menggabungkan konteks lokal dan global melalui Fast Fourier Convolution.
- MI-GAN menerima empat kanal. Kanal pertama bernilai +0,5 untuk bagian diketahui dan −0,5 untuk lubang. Tiga kanal berikutnya berupa RGB yang dinormalisasi ke [−1, 1] lalu dinolkan di lubang. Encoder dan decoder terhubung melalui skip connection. Konvolusi depthwise separable memisahkan pemrosesan spasial per kanal dan pencampuran kanal. Cabang RGB menghasilkan detail bertahap. Saat pelatihan, distilasi memanfaatkan model guru dan sinyal adversarial menilai realisme. Saat demo cukup jalankan generator.
- Loss L2 memberi penalti kuadrat untuk selisih piksel. Jika banyak jawaban mungkin, rata-rata kondisional dapat tampak buram. Loss perseptual membandingkan fitur. Loss adversarial mendorong tampilan realistis. Proyek ini memakai bobot pralatih tanpa melatih ulang atau mengisolasi pengaruh masing-masing loss.
- PSNR dan SSIM lebih tinggi berarti lebih dekat dengan acuan menurut metrik tersebut. LPIPS lebih rendah berarti jarak fitur lebih kecil. Skor seluruh foto ikut menghitung konteks yang tidak berubah. Karena itu tampilkan juga skor dalam mask.
- Mask 40% berarti luas 40%, bukan panjang sisi 40%. Karena pembulatan piksel, lihat `persen_aktual` untuk proporsi persis.

## Video yang dikumpulkan

Rekam wajah dan suara sambil menampilkan layar. Durasi maksimal 8 menit.

| Waktu | Isi rekaman |
|---|---|
| 0–1 menit | Identitas, aturan NRP, contoh foto dan frame bukti |
| 1–3 menit | Input, mask, jalankan program dan tunjukkan lokasi output |
| 3–4,5 menit | Jelaskan `square_mask` baris demi baris |
| 4,5–6 menit | Perlihatkan grid, zoom, tabel, grafik dan suara responden |
| 6–7,5 menit | Paparkan penilaian sendiri, etika, batasan dan deklarasi AI |

Uji tautan video dari akun lain yang diberi akses. Serahkan tautan video dan repo beserta PPTX dan PDF di myITS Classroom.
