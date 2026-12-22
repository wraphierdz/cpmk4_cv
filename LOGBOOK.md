# Logbook CPMK 4 · 5054241044

| Tanggal | Kegiatan | Hasil | Keputusan berikutnya |
|---|---|---|---|
| 15 Des 2026 | Memahami dan analisis brief serta materi | Track I, Telea, LaMa dan satu model deep learning, mask persegi 10/25/40% | Memilih MI-GAN dan menetapkan radius Telea untuk ablation |
| 15 Des 2026 | Membuat hipotesis prediksi sebelum eksperimen | HIPOTESIS.md tersedia. Berkas LaMa dan MI-GAN cocok dengan checksum distribusi. | Uji teknis terpisah dari data penilaian, lalu potret 10 pasang foto |
| 15 Des 2026 | Mengambil 24 foto (12 asli, 12 bukti) | 12 image yang siap digunakan untuk task inpainting | Menyiapkan data dan struktur repository |
| 16 Des 2026 | Remove 1 foto dan Mengambil 8 foto untuk kasus pengujian gambar yang sama dengan pencahayaan berbeda | Tambahan 8 foto (4 asli 4 bukti). objek foto diambil dengan pencahayaan lampu ruangan vs flash kamera dengan lampu ruang dimatikan. Remove 1 foto permukaan meja yang diambil sebelumnya. | Data prepare and inference model |
| 16 Des 2026 | Menguji Telea pada CPU serta LaMa dan MI-GAN pretrained pada NVIDIA GeForce RTX 2050 | 15 foto x 3 rasio x 3 metode menghasilkan 135 baris metrik. Setiap rekonstruksi mempertahankan piksel di luar mask. Tidak diperlukan training. | Evaluasi dan simpan metrik per citra, waktu, perangkat, grid dan zoom. |
| 16 Des 2026 | Mengubah radius Telea menjadi 1, 3, 5, 9 px pada mask 25% | 60 pengukuran termasuk 15 pengukuran radius 3 dari eksperimen utama. PSNR mask tertinggi pada radius 9, SSIM tertinggi pada radius 3, LPIPS terendah pada radius 1. | Uji foto pencahayaan |
| 16 Des 2026 | Memisahkan empat foto pencahayaan dan menguji pemulihan setelah restart | Tabel pencahayaan mencakup 36 baris. | Demonstrasi|
| 16 Des 2026 | Menambahkan demonstrasi | Demonstrasi inferensi ketiga model dengan uji waktu inferensi sesuai device dan hasil visualisasi inpainting | Dokumentasi, ppt, data perspektif orang lain(?), video |
| 20 Des 2026 | Membuat survei hasil inpainting gform | Membuat form online untuk mengumpulkan penilaian terhadap hasil inpainting yang dibuat model, total ada 15 soal/kuesioner berupa gambar mana yang paling realistis/natural dari 3 pilihan gambar hasil generate ketiga model. link form: https://forms.gle/kPVCSyVF4KZG7YTNA| Analisis data survei, dokumentasi, ppt, video |
| 22 Des 2026 | Analisis hasil survei | Analisis hasil survei yang didapat dari gform secara statistik dan perbandingan dengan hasil dari metrik evaluasi. Hasil dapat dilihat di `survei/hasil` atau melalui notebook | Dokumentasi, ppt, pdf, video |
| 22 Des 2026 | Penyelesaian dokumentasi dan laporan | Menyelesaikan laporan presentasi PPT, PDF, dan video | Submit |
