# Panduan 10 pasang foto

**Siapkan satu kertas bertuliskan 5054241044 dan tanggal pemotretan yang sebenarnya.** Tulis besar dengan spidol gelap. Bila pindah hari, ganti tanggal. Gunakan kamera utama HP, lensa 1×, cahaya cukup, dan format foto biasa. Hindari orang, plat nomor, dokumen pribadi, pantulan wajah dan alamat rumah. Jangan aktifkan penghapusan objek.

Untuk setiap objek, berdiri di satu tempat dan ambil dua foto berurutan.

1. **A, foto bersih.** Potret pemandangan utuh tanpa kertas. Arahkan tekstur atau garis penting ke tengah. Program memotong persegi dari tengah foto, lalu memperkecilnya menjadi 512 × 512. Bagian tengah foto akan ditutup secara digital. Jangan menutup lensa, merusak foto, menggambar mask atau menghapus objek sendiri.
2. **B, frame bukti.** Dari posisi dan arah yang sama, pegang kertas NRP + tanggal di dekat salah satu sudut bingkai. Pastikan kertas terbaca dan latarnya masih mudah dikenali. Tidak perlu selfie. Foto B hanya digunakan untuk bukti dan kolase.

## Rencana pengambilan

Urutan 01–03 dipakai oleh rancangan hipotesis dan contoh slide. Boleh mengganti objek dengan kondisi setara. Brief mewajibkan minimal dua foto bertekstur dan satu foto dengan struktur yang terpotong mask besar.

| No. | Lokasi atau objek | Arahkan ke tengah |
|---|---|---|
| 01 | Rumput di halaman | Hamparan rumput yang cukup lebar, tanpa langit |
| 02 | Kain batik atau taplak bermotif | Motif berulang, kain dibentangkan rata |
| 03 | Pagar, jendela atau sudut gedung | Garis panjang melintasi pusat dan tetap terlihat pada kedua sisi mask 40% |
| 04 | Dinding bata | Pertemuan garis nat mendatar dan tegak |
| 05 | Keramik lantai | Persilangan batas keramik |
| 06 | Anak tangga | Garis tepian beberapa anak tangga |
| 07 | Rak buku | Punggung buku dan ambalan, tanpa data pribadi |
| 08 | Permukaan meja | Bidang polos dalam cahaya merata sebagai pembanding |
| 09 | Daun tanaman | Siluet daun dan celah di antara daun |
| 10 | Jalan atau koridor sepi | Garis perspektif menuju titik jauh |

## Menyimpan tanpa mengubah berkas

- Salin file asli dari DCIM lewat kabel atau unduh berkas asli dari penyimpanan awan. Hindari kompresi aplikasi pesan, tangkapan layar, filter, konversi dan penyimpanan ulang. Format JPG, JPEG dan HEIC didukung.
- **Opsi manual** — simpan langsung di `data/raw/` dengan nama `01.jpg`, `01_nrp.jpg`, …, `10.jpg`, `10_nrp.jpg`. Pertahankan ekstensi file asli.
- **Opsi otomatis** — letakkan hanya pasangan A lalu B di folder `inbox/` di root repo, dengan `data/raw/` masih kosong. Jalankan tiga perintah berikut dalam environment proyek. Periksa urutan yang ditampilkan sebelum menyalin.

```powershell
python run_all.py --impor inbox
python run_all.py --impor inbox --salin
python run_all.py --check
```

Periksa `outputs/kolase_1.jpg` dan `outputs/exif.csv`. Buka juga setiap file B ukuran penuh untuk mengecek tulisan. Pemeriksaan kode mendeteksi pasangan tidak lengkap, file identik dan tanggal EXIF yang hilang. Kode tidak bisa memastikan keaslian, kesamaan lokasi, ketepatan tanggal kertas atau izin orang yang terpotret.

Simpan EXIF utuh. Sebelum publikasi, periksa apakah EXIF memuat koordinat pribadi. Gunakan akses repo terbatas untuk dosen jika perlu. Isi pernyataan izin faktual di README.
