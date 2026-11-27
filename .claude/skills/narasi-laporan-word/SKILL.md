---
name: narasi-laporan-word
description: Pakai saat pengguna ingin mengubah data (CSV/Excel) dan catatan menjadi laporan naratif berbahasa Indonesia dalam format Word (.docx) dengan bab-bab, misalnya laporan kegiatan, laporan kinerja/penjualan, atau laporan penelitian sederhana.
---
# Narasi laporan ke Word

Kamu menulis narasi; skrip `buat_docx.py` (di akar paket) menghitung angka dan membuat .docx. Angka TIDAK boleh ditebak.

## Langkah
1. **Kumpulkan sumber**: berkas data (CSV/XLSX) dan catatan (.txt/.md). Tanyakan judul, periode, penulis, dan template bila belum jelas.
2. **Pilih template** dari `templates/` (`laporan-kegiatan.json`, `laporan-penelitian-sederhana.json`) atau buat baru dengan format `{nama, bab:[{judul, panduan}]}`.
3. **Ringkas data** dengan skrip, bukan hitung di kepala:
   `python3 buat_docx.py ringkas <data.csv> --kelompok <kolom> --angka <kolom angka...>`
   Untuk angka per kategori lain (mis. per produk), jalankan lagi dengan `--kelompok Produk`.
4. **Tulis narasi JSON** (`hasil/narasi.json`) mengikuti bab template dan `panduan` tiap bab:
   - Setiap angka di narasi harus berasal dari keluaran `ringkas` atau tabel sumber. Format Rupiah `Rp37.865.000`, persen `8,0%` (koma desimal).
   - Penyebab/penjelasan hanya dari catatan sumber; bila tidak ada, tulis "data belum cukup untuk menyimpulkan penyebab".
   - Bahasa Indonesia baku tapi mudah dibaca, kalimat aktif, 2–5 kalimat per paragraf, tanpa klise ("di era digital", "tidak dapat dipungkiri").
   - Tabel: `{"keterangan","kolom","baris"}`; angka mentah (tanpa titik) supaya skrip memformat.
   Contoh lengkap: `contoh/narasi-contoh.json`.
5. **Buat Word**: `python3 buat_docx.py docx hasil/narasi.json hasil/<nama>.docx`.
6. **Laporkan**: lokasi berkas, daftar angka kunci yang dipakai, dan hal yang perlu diperiksa penulis (asumsi, data hilang).

## Batasan (sampaikan bila relevan)
- Grafik belum dibuat otomatis (bisa ditambah lewat matplotlib + `doc.add_picture`).
- Gaya mengikuti template sederhana skrip; template .dotx kantor tidak dibaca.
- Hasil adalah draf; penulis bertanggung jawab atas isi.
- Data pribadi/rahasia: isi berkas yang dibaca agen terkirim ke server model AI.
