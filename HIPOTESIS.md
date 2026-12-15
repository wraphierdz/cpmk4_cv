# Hipotesis sebelum eksperimen

15 Desember 2026 · 5054241044 · Track I

Pertanyaan penelitian saya adalah bagaimana luas bagian yang hilang memengaruhi ketepatan dan realisme rekonstruksi foto lingkungan sehari-hari.

1. Pada mask 40%, LaMa diprediksi memberi rata-rata LPIPS di dalam mask paling rendah di antara ketiga metode. Fast Fourier Convolution memberi akses ke pola yang berjauhan, termasuk garis yang terputus oleh persegi besar.
2. Pada dua foto tekstur (01 dan 02) dengan mask 25%, MI-GAN diprediksi menghasilkan rata-rata LPIPS mask lebih rendah daripada Telea. Pelatihan adversarial dapat menghasilkan detail tekstur, sedangkan Telea mengandalkan informasi lokal.
3. Saat luas mask naik dari 10% ke 40%, rata-rata SSIM mask Telea diprediksi turun. Piksel pusat semakin jauh dari sampel asli di tepi sehingga perkiraan lokal makin bergantung pada isian terdahulu.

Gunakan pasangan foto dan mask identik, radius utama Telea 3 px dan rata-rata per foto dengan bobot sama. Uji radius 1, 3, 5, 9 px pada mask 25% secara terpisah. Laporkan hasil yang seri sebagai seri. Penilaian realisme oleh responden diukur terpisah dari kesesuaian terhadap foto asli.

Rumusan awal dibantu Codex. Catat penilaian setiap hipotesis di `analisis.json` setelah pengukuran. Pertahankan dokumen ini sebagai catatan prediksi awal.
