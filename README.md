# Skill Narasi Laporan Word

Paket skill agent untuk Claude Code / Codex: membaca data (CSV/Excel) dan catatan, lalu menulis narasi laporan per bab ke Word (.docx). Angka dihitung skrip Python (`buat_docx.py ringkas`), narasi ditulis AI mengikuti template bab, lalu `buat_docx.py docx` membuat dokumen lengkap dengan tabel.

> **Prototipe — batasan jujur**
> - Hasil = **draf**. AI bisa salah menafsirkan; periksa setiap angka dan kalimat sebelum dikirim.
> - Skill mewajibkan angka dari skrip, tapi tetap cek ulang. Penyebab/penjelasan hanya boleh dari catatan sumber.
> - Grafik belum otomatis; gaya dokumen sederhana (tidak membaca template .dotx kantor).
> - Data yang dibaca agen terkirim ke server model AI. Jangan pakai data rahasia/pribadi tanpa izin.
> - Butuh Python 3 + `python-docx` + `openpyxl`, dan Claude Code (berbayar/kuota) atau Codex.

## Fitur
- Skill `narasi-laporan-word` dengan langkah kerja jelas
- Ringkasan data otomatis: total, per kelompok, perubahan % antar periode
- 2 template bab: laporan kegiatan/kinerja, laporan penelitian sederhana (BAB I–V)
- Narasi JSON → .docx: judul, bab, paragraf rata kiri-kanan, poin, tabel bergaya, keterangan tabel
- Format angka Indonesia (titik ribuan)
- Contoh data fiktif + contoh narasi + hasil .docx
- Bisa dipakai di Claude Code, Codex, atau tanpa AI (JSON ditulis sendiri)

## Cara pakai
1. Pasang Python 3 lalu `pip install python-docx openpyxl`.
2. Ekstrak paket. Taruh data & catatanmu di folder paket (mis. `data/`).
3. **Claude Code:** buka terminal di folder paket, jalankan `claude`, tulis: "buat laporan kinerja dari data/penjualan.csv dan data/catatan.txt pakai template laporan-kegiatan". Skill terbaca otomatis dari `.claude/skills/`.
4. **Codex:** jalankan `codex` di folder paket; `AGENTS.md` mengarahkan Codex ke SKILL.md.
5. Hasil di `hasil/*.docx`. Buka di Word/LibreOffice/Google Docs, periksa, rapikan.
6. Mau coba tanpa AI: `python3 buat_docx.py docx contoh/narasi-contoh.json hasil/coba.docx`.

## Struktur folder
```
.claude/skills/narasi-laporan-word/SKILL.md   skill utama
.claude/skills/ubah-skill-narasi-laporan-word/ skill untuk mengubah paket
buat_docx.py                                   ringkas data & tulis .docx
templates/                                     template bab (JSON)
contoh/                                        data fiktif, catatan, narasi & hasil contoh
index.html                                     halaman panduan (pratinjau)
AGENTS.md, DESIGN.md
```

## Ubah brand/gaya dokumen
Font, ukuran, margin, gaya tabel di `tulis_docx()` (`buat_docx.py`). Halaman panduan: token di `index.html` (lihat `DESIGN.md`).

## Ubah pakai Claude
- **Claude Code / Claude Desktop:** buka folder paket, skill di `.claude/skills` terbaca otomatis.
- **claude.ai:** unggah ZIP skill (tombol "Unduh Skill" di malikisaputra.biz.id/kode) lewat Customize › Skills › "+" › Create skill › Upload a skill (folder skill sebagai akar ZIP). Syarat: "Code execution and file creation" aktif di Settings › Capabilities (Free/Pro/Max); di Team/Enterprise diatur Owner. Sumber: support.claude.com/en/articles/12512180 (dicek 6 Nov 2026). Catatan: di claude.ai, unggah juga `buat_docx.py` dan template bersama datamu.

## Mau hasil lebih maksimal?
- impeccable — https://github.com/pbakaus/impeccable (Apache-2.0, dicek 6 Nov 2026)
- ui-ux-pro-max — https://github.com/nextlevelbuilder/ui-ux-pro-max-skill (MIT menurut GitHub API, dicek 6 Nov 2026)

## Lisensi
Lisensi Nonkomersial Maliki Studio (kredit wajib, dilarang dijual) (lihat `LICENSE`).

Dibuat oleh Maliki Studio — malikisaputra.biz.id, follow TikTok/IG @malikisaputra

<!-- panduan-ai-maliki -->
## Ubah sendiri sesuai kebutuhanmu pakai AI

Kamu tidak perlu jago coding. Template ini sudah disiapkan supaya mudah diubah AI: ada **AGENTS.md** (aturan proyek untuk AI), **DESIGN.md** (gaya desain), dan skill Claude di folder `.claude/skills/`. Pilih salah satu cara di bawah.

### Cara 1: ChatGPT, Claude, atau Gemini di browser (paling gampang, gratis)
1. Unduh ZIP template ini, lalu ekstrak.
2. Buka chatgpt.com, claude.ai, atau gemini.google.com.
3. Unggah berkas yang mau diubah (biasanya `index.html`, `style.css`, `app.js`, atau berkas data). Unggah juga `AGENTS.md` dan `DESIGN.md` (kalau ada) biar AI paham aturannya. ChatGPT juga bisa menerima ZIP utuh.
4. Tulis permintaanmu (contoh di bawah), lalu minta: "Kirim ulang berkas yang diubah secara utuh."
5. Ganti berkas lama dengan hasil dari AI, lalu buka `index.html` di browser untuk cek.

### Cara 2: Claude Code (paling rapi untuk perubahan besar)
1. Pasang Claude Code (lihat claude.com/claude-code), atau pakai aplikasi Claude Desktop tab Code.
2. Buka folder template ini, lalu jalankan `claude` di terminal folder itu.
3. Tulis permintaanmu. Kalau ada folder `.claude/skills/ubah-…`, Claude Code otomatis memakainya, jadi hasilnya tetap mengikuti desain aslinya.

### Cara 3: Codex (OpenAI)
1. Pasang Codex CLI atau pakai Codex di aplikasi ChatGPT.
2. Buka folder template, jalankan `codex`. Codex otomatis membaca `AGENTS.md`.
3. Tulis permintaanmu, cek perubahannya, lalu setujui.

### Cara 4: Google Antigravity atau Gemini CLI (gratis)
1. Antigravity: buka aplikasinya, pilih **Open Folder** ke folder template ini, lalu tulis permintaan di panel agen.
2. Gemini CLI: jalankan `gemini` di folder template.
3. Di awal, tulis: "Baca AGENTS.md dan DESIGN.md dulu sebelum mengubah apa pun."

### Contoh permintaan yang bisa langsung kamu pakai
- "Ganti nama, logo teks, dan warna utama jadi hijau tua sesuai usahaku: [nama usaha]."
- "Tambahkan kolom [nama kolom] di formulir dan tampilkan di daftar."
- "Ubah semua data contoh jadi data usahaku: [tempel datanya]."
- "Tambahkan halaman/menu baru untuk [kebutuhan], gaya desainnya sama dengan yang sudah ada."
- "Jelaskan dulu cara kerja aplikasi ini dengan bahasa sederhana, baru ubah [bagian]."

### Tips biar hasilnya bagus
- Satu permintaan = satu perubahan. Cek dulu hasilnya, baru minta yang berikutnya.
- Simpan salinan folder asli sebelum mengubah, jadi bisa balik kalau ada yang rusak.
- Kalau ada error, salin pesan errornya (klik kanan > Inspect > Console) lalu tempel ke AI.
- Data aplikasi tersimpan di browser (localStorage). Backup dulu sebelum ganti versi.
- Jangan hapus kredit "Template oleh @malikisaputra", dan template ini **tidak boleh diperjualbelikan** tanpa izin. Mau menjual atau kerja sama? Diskusikan dulu dengan kreatornya (@malikisaputra).

Masih bingung? Komen di TikTok/IG **@malikisaputra**, nanti aku bantu.
