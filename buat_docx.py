# kredit-maliki: Template oleh Maliki Saputra (@malikisaputra) — https://malikisaputra.biz.id. Lisensi Nonkomersial Maliki Studio: wajib kredit, dilarang dijual (lihat LICENSE).
"""Dua perintah:
  1) Ringkas data (bahan untuk AI menulis narasi, angka dihitung skrip, bukan ditebak AI):
       python3 buat_docx.py ringkas contoh/penjualan-kuartal3.csv --kelompok Bulan --angka Unit Pendapatan Biaya
  2) Tulis .docx dari narasi JSON (ditulis AI mengikuti templates/<nama>.json):
       python3 buat_docx.py docx contoh/narasi-contoh.json hasil/laporan.docx
Format narasi JSON:
  {"judul": "...", "subjudul": "...", "penulis": "...", "tanggal": "...",
   "bab": [{"judul": "...", "paragraf": ["...", "..."], "poin": ["..."],
            "tabel": {"kolom": [..], "baris": [[..]], "keterangan": "Tabel 1 ..."}}]}
Butuh: pip install python-docx openpyxl"""
import argparse, csv, json, sys
from collections import OrderedDict
from pathlib import Path


def baca_tabel(path):
    p = Path(path)
    if p.suffix.lower() in (".xlsx", ".xlsm"):
        from openpyxl import load_workbook
        rows = [list(r) for r in load_workbook(p, data_only=True).active.iter_rows(values_only=True)]
        kepala = [str(h) for h in rows[0]]
        return [dict(zip(kepala, r)) for r in rows[1:] if any(v is not None for v in r)]
    with open(p, encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def angka(v):
    try:
        return float(str(v).replace(".", "").replace(",", ".")) if isinstance(v, str) and v.count(".") > 1 else float(v)
    except (TypeError, ValueError):
        return None


def ringkas(path, kelompok, kolom_angka):
    data = baca_tabel(path)
    hasil = {"berkas": str(path), "jumlah_baris": len(data), "kolom": list(data[0].keys()) if data else []}
    if not kolom_angka:
        kolom_angka = [k for k in hasil["kolom"] if all(angka(d[k]) is not None for d in data)]
    hasil["total"] = {k: sum(angka(d[k]) or 0 for d in data) for k in kolom_angka}
    if kelompok:
        g = OrderedDict()
        for d in data:
            x = g.setdefault(str(d[kelompok]), {k: 0.0 for k in kolom_angka})
            for k in kolom_angka:
                x[k] += angka(d[k]) or 0
        hasil["per_" + kelompok] = g
        nama = list(g)
        perubahan = {}
        for a, b in zip(nama, nama[1:]):
            perubahan[f"{a}→{b}"] = {k: (round((g[b][k] - g[a][k]) / g[a][k] * 100, 1) if g[a][k] else None) for k in kolom_angka}
        hasil["perubahan_persen"] = perubahan
    return hasil


def rupiah_atau_angka(v):
    return f"{v:,.0f}".replace(",", ".") if isinstance(v, (int, float)) else str(v)


def tulis_docx(narasi, keluar):
    from docx import Document
    from docx.shared import Pt, Cm
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    n = json.loads(Path(narasi).read_text(encoding="utf-8"))
    doc = Document()
    for s in doc.sections:
        s.top_margin = s.bottom_margin = Cm(2.5)
        s.left_margin, s.right_margin = Cm(3), Cm(2.5)
    st = doc.styles["Normal"]
    st.font.name, st.font.size = "Calibri", Pt(11.5)
    st.paragraph_format.line_spacing = 1.3
    t = doc.add_heading(n.get("judul", "Laporan"), level=0)
    t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for k in ("subjudul", "penulis", "tanggal"):
        if n.get(k):
            p = doc.add_paragraph(n[k])
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    no_tabel = 0
    for bab in n["bab"]:
        doc.add_heading(bab["judul"], level=1)
        for par in bab.get("paragraf", []):
            p = doc.add_paragraph(par)
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.first_line_indent = Cm(1)
        for poin in bab.get("poin", []):
            doc.add_paragraph(poin, style="List Bullet")
        tb = bab.get("tabel")
        if tb:
            no_tabel += 1
            ket = doc.add_paragraph(tb.get("keterangan", f"Tabel {no_tabel}"))
            ket.alignment = WD_ALIGN_PARAGRAPH.CENTER
            ket.runs[0].italic = True
            tabel = doc.add_table(rows=1, cols=len(tb["kolom"]))
            tabel.style = "Light Grid Accent 1"
            for c, h in zip(tabel.rows[0].cells, tb["kolom"]):
                c.text = str(h)
            for b in tb["baris"]:
                for c, v in zip(tabel.add_row().cells, b):
                    c.text = rupiah_atau_angka(v)
            doc.add_paragraph()
    p = doc.add_paragraph("Draf disusun dengan bantuan AI dari data yang tersedia; angka & isi wajib diperiksa penulis.")
    p.runs[0].italic, p.runs[0].font.size = True, Pt(9)
    Path(keluar).parent.mkdir(parents=True, exist_ok=True)
    doc.save(keluar)
    return keluar


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("ringkas")
    r.add_argument("berkas")
    r.add_argument("--kelompok")
    r.add_argument("--angka", nargs="*")
    d = sub.add_parser("docx")
    d.add_argument("narasi")
    d.add_argument("keluar", nargs="?", default="hasil/laporan.docx")
    a = ap.parse_args()
    if a.cmd == "ringkas":
        json.dump(ringkas(a.berkas, a.kelompok, a.angka), sys.stdout, ensure_ascii=False, indent=2)
        print()
    else:
        print("Ditulis:", tulis_docx(a.narasi, a.keluar))
