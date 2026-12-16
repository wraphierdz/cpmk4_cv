# Logbook CPMK 4 · 5054241044

| Tanggal | Kegiatan | Hasil | Keputusan berikutnya |
|---|---|---|---|
| 15 Des 2026 | Memahami dan analisis brief serta materi | Track I, Telea, LaMa dan satu model deep learning, mask persegi 10/25/40% | Memilih MI-GAN dan menetapkan radius Telea untuk ablation |
| 15 Des 2026 | Membuat hipotesis prediksi sebelum eksperimen | HIPOTESIS.md tersedia. Berkas LaMa dan MI-GAN cocok dengan checksum distribusi. | Uji teknis terpisah dari data penilaian, lalu potret 10 pasang foto |
| 15 Des 2026 | Mengambil 24 foto (12 asli, 12 bukti) | 12 image yang siap digunakan untuk task inpainting | Menyiapkan data dan struktur repository |
| 16 Des 2026 | Mengambil 8 foto untuk kasus pengujian gambar yang sama dengan pencahayaan berbeda | Tambahan 8 foto (4 asli 4 bukti). objek foto diambil dengan pencahayaan lampu ruangan vs flash kamera dengan lampu ruang dimatikan  | Data prepare and training |
| 16 Des 2026 | Memeriksa folder asli dan bukti serta menyusun data/raw | Tersedia 15 pasang dari 16 pasang yang tercatat di atas. Semua 30 JPEG berbeda dan salinan identik dengan sumber menurut SHA-256. Tidak ditemukan blok EXIF. | Periksa kembali file kamera untuk melengkapi EXIF dan pasangan yang belum tersedia. |
| 16 Des 2026 | Menetapkan ID foto sebelum inferensi | 01 rumput, 02 kerikil, 03 pagar. Foto 12 dan 13 dipasangkan dengan bukti meja menurut pencahayaan. Urutan lengkap di data/pasangan.csv. | Gunakan 15 foto bersih saja untuk inferensi dengan bobot pralatih. |
