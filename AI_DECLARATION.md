# AI Usage Declaration

Wijdan Razefi Al Hawwari · 5054241044 · 15 Desember 2026

| Kolom | Keterangan |
|---|---|
| Alat | OpenAI Codex, berbasis GPT-6. Nomor build aplikasi belum diverifikasi. |
| Tujuan | Memahami penugasan dan materi, menyiapkan rancangan eksperimen, menulis kode dan tes, debugging, mendokumentasikan pemakaian, menyiapkan struktur presentasi. |
| Prompt utama | “bantu aku ngelarin tugas cpmk4 ini. kasi tau aku juga ini aku disuruh ngapain, tugasnya tentang apa. NRP ku 5054241044. jadi 3 digit terakhir nya itu 044.” Dilanjutkan permintaan kode, deliverables, PPT, logbook, dan gitignore. |
| Arahan tambahan | “nama sudah benar, template ppt ikuti style dan aset yang dipake pdf cpmk4” |
| Bagian dari AI | Versi awal seluruh baris `download_models.py`, `foto.py`, `inpainting.py`, `run_all.py`, `survei.py`, `presentasi.py`, `test_pipeline.py`, konfigurasi dan dokumentasi. Rumusan prediksi dalam HIPOTESIS.md, log teknis 15 Desember, materi dan tata letak slide 1–14 termasuk tempat isian. Master memakai materi ITS yang diberikan. |
| Yang diarahkan mahasiswa | Mengonfirmasi nama dan meminta penyesuaian aset serta gaya dengan PDF brief CPMK4 agar tampilan selaras dengan materi tugas. |
| Perubahan mandiri lanjutan | **Lengkapi setelah meninjau dan menguji sendiri.** Catat file atau slide yang diubah, alasan dan cara memverifikasi. |

## Contoh keluaran AI yang salah dan perbaikannya

Generator awal berhasil menyimpan berkas PPTX, tetapi PowerPoint gagal membukanya secara normal dengan kode `0x80070570`. Saat pengujian oleh Codex, berkas kosong pembanding bisa dibuka pada aplikasi yang sama. Jadi keberhasilan menulis file belum cukup untuk memastikan kompatibilitas.

Codex membuka draf dengan mode perbaikan PowerPoint, menyimpan ulang master tanpa slide, lalu membuat ulang presentasi. Uji ulang melalui pembukaan normal berhasil dan ekspor PDF menghasilkan 14 halaman. Pratinjau seluruh slide diperiksa. Perbaikan otomatis ini perlu dibedakan dari perubahan mandiri mahasiswa.

## Batas kontribusi

- Pengujian teknis menggunakan array acak terisolasi dan jawaban unit test sementara. Keduanya dikecualikan dari data penilaian dan presentasi tugas.
- Foto personal beserta frame bukti, izin, pilihan responden dan video harus nyata.
- Analisis tiga kasus gagal dan perbandingan hipotesis dengan hasil ditulis sendiri oleh mahasiswa tanpa AI. Kolom tersebut masih kosong pada draf awal.
