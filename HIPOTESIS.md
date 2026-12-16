# Hipotesis sebelum eksperimen

15 Desember 2026 | 5054241044 | Track I

1. Pada mask 40%, LaMa diprediksi memberi rata-rata LPIPS di dalam mask paling rendah di antara ketiga metode. Fast Fourier Convolution memberi akses ke pola yang berjauhan, termasuk garis yang terputus oleh persegi besar.
2. Pada dua foto tekstur (01 dan 02) dengan mask 25%, MI-GAN diprediksi menghasilkan rata-rata LPIPS mask lebih rendah daripada Telea. Training adversarial dapat menghasilkan detail tekstur, sedangkan Telea mengandalkan informasi lokal.
3. Saat luas mask naik dari 10% ke 40%, rata-rata SSIM mask Telea diprediksi turun, karena piksel pusat semakin jauh dari sampel asli di tepi sehingga perkiraan lokal makin bergantung pada isian terdahulu.
