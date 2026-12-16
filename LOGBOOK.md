# Logbook CPMK 4 · 5054241044

| Tanggal | Kegiatan | Hasil | Keputusan berikutnya |
|---|---|---|---|
| 15 Des 2026 | Memahami dan analisis brief serta materi | Track I, Telea, LaMa dan satu model deep learning, mask persegi 10/25/40% | Memilih MI-GAN dan menetapkan radius Telea untuk ablation |
| 15 Des 2026 | Membuat hipotesis prediksi sebelum eksperimen | HIPOTESIS.md tersedia. Berkas LaMa dan MI-GAN cocok dengan checksum distribusi. | Uji teknis terpisah dari data penilaian, lalu potret 10 pasang foto |
| 15 Des 2026 | Mengambil 24 foto (12 asli, 12 bukti) | 12 image yang siap digunakan untuk task inpainting | Menyiapkan data dan struktur repository |
| 16 Des 2026 | Mengambil 8 foto untuk kasus pengujian gambar yang sama dengan pencahayaan berbeda | Tambahan 8 foto (4 asli 4 bukti). objek foto diambil dengan pencahayaan lampu ruangan vs flash kamera dengan lampu ruang dimatikan  | Data prepare and training |
| 16 Des 2026 | Memeriksa folder asli dan bukti serta menyusun data/raw | Tersedia 15 pasang dari 16 pasang yang tercatat di atas. Semua 30 JPEG berbeda dan salinan identik dengan sumber menurut SHA-256. Tidak ditemukan blok EXIF. | Periksa kembali file kamera untuk melengkapi EXIF dan pasangan yang belum tersedia. |
| 16 Des 2026 | Menetapkan ID foto sebelum inferensi | 01 rumput, 02 kerikil, 03 pagar. Foto 12 dan 13 dipasangkan dengan bukti meja menurut pencahayaan. Urutan lengkap di data/pasangan.csv. | Gunakan 15 foto bersih saja untuk inferensi dengan bobot pralatih. |
| 16 Des 2026 | Memindahkan tujuh modul Python ke satu notebook dan menguji demo pada kernel baru | Demo otomatis memproses pagar berukuran 1200 x 1600. Uji mask eksternal dan radius 9 menghasilkan keluaran Telea identik dengan eksperimen. | Siapkan dua jalur input untuk demo dosen. |
| 16 Des 2026 | Menguji Telea pada CPU serta LaMa dan MI-GAN pralatih pada NVIDIA GeForce RTX 2050 | 15 foto x 3 rasio x 3 metode menghasilkan 135 baris metrik. Setiap rekonstruksi mempertahankan piksel di luar mask. Tidak diperlukan training. | Simpan metrik per citra, waktu, perangkat, grid dan zoom. |
| 16 Des 2026 | Mengubah radius Telea menjadi 1, 3, 5, 9 px pada mask 25% | 60 pengukuran termasuk 15 pengukuran radius 3 dari eksperimen utama. PSNR mask tertinggi pada radius 9, SSIM tertinggi pada radius 3, LPIPS terendah pada radius 1. | Bandingkan hasil angka dengan persepsi responden. |
| 16 Des 2026 | Memisahkan empat foto pencahayaan dan menguji pemulihan setelah restart | Tabel pencahayaan mencakup 36 baris. Saat dijalankan lagi, 45 kasus dibaca dari cache dengan checksum yang cocok. Lima unit test lulus. | Pertahankan kondisi eksperimen yang sama selama survei. |
| 16 Des 2026 | Membuat 5 formulir acak, lampiran visual dan memperbarui slide | Tersedia 15 soal per formulir, lampiran PDF 45 halaman dan presentasi 14 slide. Saat ekspor belum ada respons. | Kumpulkan suara minimal lima orang, verifikasi sumber foto, isi analisis pribadi dan perbarui presentasi. |

## Rencana berikutnya

- Minggu berikutnya, catat tanggal pengerjaan sebenarnya, hasil survei, revisi, dan hasil uji demo input baru.
- Periksa izin foto, EXIF, deklarasi AI, video serta akses tautan sebelum pengumpulan pada 23 Desember 2026.
