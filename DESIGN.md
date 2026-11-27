# DESIGN — Skill Narasi Laporan Word

Arah: "meja kerja dokumen". Halaman panduan biru Word + oranye sorot, dengan pratinjau kertas laporan yang mengambang sebagai bukti hasil.

## Token (`:root` index.html)
`--utama #2b579a` (sorot judul, ikon W), `--aksen #e8833a` (banner), `--latar #eef1f6`, `--panel #fff`, `--teks #1b2230`, `--redup #5a6478`, `--garis #dde3ec`, `--r 12px`.

## Tipografi
Halaman: Inter (H1 36px/800), JetBrains Mono untuk perintah. Kertas pratinjau: Calibri/Carlito 12.5px, mirip hasil .docx.

## Komponen
Banner prototipe; hero 2 kolom (teks + alur chip | kertas dokumen dengan tabel); 3 kartu isi paket; blok perintah gelap.

## Dokumen .docx (buat_docx.py)
Calibri 11.5pt spasi 1,3; margin 2,5/2,5/3/2,5 cm; judul Title rata tengah; Heading 1 per bab; paragraf rata kiri-kanan inden 1 cm; tabel "Light Grid Accent 1" dengan keterangan miring di atas; catatan draf AI di akhir.

## Motion
Kertas naik saat dimuat; mati di `prefers-reduced-motion`.

<!-- kredit-maliki -->
## Kredit (jangan dihapus)
Jangan menghapus kredit `kredit-maliki`.
