# Latihan demo dan video

## Live demo sekitar 4 menit, dilanjutkan tanya jawab sekitar 6 menit

Pilih kernel proyek di [notebook CPMK4](CPMK4_5054241044.ipynb). Latih demo dari kernel baru dengan menjalankan hanya sel kode paling bawah. Pastikan kedua bobot model sudah tersedia sebelum asesmen. Pengaturan awal memakai foto pagar dan mask otomatis. Untuk contoh dengan mask eksternal setelah eksperimen, ubah variabel di awal sel itu.

```python
FOTO = r"outputs/03_40/Acuan.png"
MASK = r"outputs/03_40/mask.png"
RADIUS = 3
METODE = "semua"
```

1. Ganti kedua path dengan file dosen. Putih berarti hilang. Bila hitam yang hilang, ubah `BALIK_MASK = True`. Jika file dosen sudah berlubang, tetap gunakan file itu dan mask-nya. Tidak ada klaim skor tanpa acuan utuh.
2. Buka `grid.png` di path yang dicetak. Tunjukkan masukan, hasil dan zoom. Jelaskan bahwa detail hasil prediksi belum tentu sama dengan kenyataan.
3. Sebelum mengubah radius, jelaskan prediksi. Radius lebih besar memberi Telea lebih banyak tetangga dan dapat memperhalus variasi lokal serta menambah waktu. Pengaruh sebenarnya perlu dilihat pada input tersebut. Radius ini hanya milik Telea.
4. Coba `RADIUS = 9` dan `METODE = "Telea"`, jalankan sel itu lagi, lalu bandingkan dua grid. Pilihan `PERANGKAT = "auto"` memakai CPU bila CUDA tidak tersedia. Demo tidak melakukan pemanasan model seperti pengukuran utama.

## Fungsi inti untuk dijelaskan baris demi baris

Buka fungsi `square_mask` di sel demo paling bawah. Fungsi ini dipakai saat eksperimen pada citra persegi. Untuk memperlihatkannya langsung, jalankan `display(Image.fromarray(square_mask(25)))` di akhir sel. Mode demo menghitung sisi persegi dari luas bingkai asli agar tetap sesuai pada foto potret.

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
