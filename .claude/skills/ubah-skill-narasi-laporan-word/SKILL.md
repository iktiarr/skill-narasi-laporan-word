---
name: ubah-skill-narasi-laporan-word
description: Pakai saat pengguna ingin mengubah atau menambah template bab, gaya dokumen Word (font, margin, tabel, kop), fitur ringkasan data, atau halaman panduan di paket Skill Narasi Laporan Word.
---
# Ubah Skill Narasi Laporan Word

## Peta berkas
- `.claude/skills/narasi-laporan-word/SKILL.md` — langkah kerja agen (jangan hapus aturan "angka dari skrip").
- `buat_docx.py` — `baca_tabel()` CSV/XLSX, `ringkas()` (total, per kelompok, perubahan %), `tulis_docx()` (gaya, judul, bab, poin, tabel), CLI `ringkas` / `docx`.
- `templates/*.json` — `{nama, bab:[{judul, panduan}]}`.
- `contoh/` — data FIKTIF, `narasi-contoh.json` (format acuan), `hasil-contoh.docx`.
- `index.html` + `DESIGN.md` — halaman panduan.

## Cara menambah
- **Template baru**: JSON di `templates/`, sebutkan di SKILL.md utama.
- **Grafik**: di `tulis_docx()`, bila bab punya `"grafik": {"label":[..],"nilai":[..]}`, buat PNG dengan matplotlib ke folder sementara lalu `doc.add_picture(path, width=Cm(14))`; tambahkan `matplotlib` ke syarat README.
- **Kop/logo**: `doc.sections[0].header.paragraphs[0]` + `add_run().add_picture()`.
- **Nomor halaman / daftar isi**: field Word lewat `OxmlElement('w:fldSimple')` (`PAGE`, `TOC \o "1-3"`), beri catatan agar pengguna menekan Update Field.

## Aturan aman
- Angka narasi harus berasal dari `ringkas()`; jangan melemahkan aturan ini.
- Jangan timpa berkas sumber pengguna; keluaran ke `hasil/`.
- Contoh data tetap fiktif. Tanpa build tool. Halaman panduan: jaga token, kontras AA, fokus, responsif, reduced-motion (lihat DESIGN.md).
- Uji: `python3 buat_docx.py docx contoh/narasi-contoh.json hasil/uji.docx` lalu buka hasilnya.

## Contoh permintaan
1. **"Ganti font laporan jadi Times New Roman 12 spasi 1,5"** → `st.font`, `line_spacing` di `tulis_docx()`.
2. **"Tambah template laporan PKL"** → `templates/laporan-pkl.json` (Pendahuluan, Profil Instansi, Kegiatan, Penutup).
3. **"Tambah grafik batang pendapatan"** → lihat "Grafik".
4. **"Tambah kop instansi"** → lihat "Kop/logo".
5. **"Ringkasan juga hitung rata-rata"** → tambah `rata` di `ringkas()`.
6. **"Ganti warna halaman panduan"** → `--utama` di index.html.

<!-- kredit-maliki -->
## Kredit (jangan dihapus)
Jangan menghapus kredit `kredit-maliki`.
