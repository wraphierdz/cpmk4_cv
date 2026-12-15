"""Bangun 14 slide dari master ITS, data eksperimen, dan tulisan mahasiswa."""
import argparse
import csv
import json
from pathlib import Path
import subprocess

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.util import Inches, Pt

BLUE, NAVY, GOLD = "107BC2", "182E56", "FCB915"
PALE, CREAM, WHITE = "EDF3FA", "FFF0C9", "FFFFFF"
NAME = "Wijdan Razefi Al Hawwari"
ID = "5054241044"
OUT = Path("outputs")
ROOT = Path("presentasi")
STEM = "CPMK4_5054241044"
color = RGBColor.from_string
u = Inches


def block(s, x, y, w, h, fill, rounded=False):
    kind = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shape = s.shapes.add_shape(kind, u(x), u(y), u(w), u(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = color(fill)
    shape.line.fill.background()
    shape.shadow.inherit = False
    if rounded:
        shape.adjustments[0] = 0.08
    return shape


def txt(s, x, y, w, h, text, size=24, bold=False, ink=NAVY, align="left", font="Arial"):
    shape = s.shapes.add_textbox(u(x), u(y), u(w), u(h))
    frame = shape.text_frame
    frame.margin_left = frame.margin_right = frame.margin_top = frame.margin_bottom = 0
    frame.auto_size = MSO_AUTO_SIZE.NONE
    frame.word_wrap = True
    frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    frame.text = text
    for p in frame.paragraphs:
        p.alignment = {"center": PP_ALIGN.CENTER, "right": PP_ALIGN.RIGHT, "left": PP_ALIGN.LEFT}[align]
        p.space_after = Pt(0)
        p.font.name, p.font.size, p.font.bold = font, Pt(size), bold
        p.font.color.rgb = color(ink)
    return shape


def page(prs, title="", layout=4):
    s = prs.slides.add_slide(prs.slide_layouts[layout])
    for shape in list(s.shapes):
        el = shape.element
        el.getparent().remove(el)
    if title:
        txt(s, 1, 1.84, 18, 1.08, title, 42, True, NAVY, font="Raleway Black")
        txt(s, 10, 10.53, 8.93, .5, f"Visi Komputer    /    {ID}       •       {len(prs.slides):02}",
            17, True, BLUE, "right")
    return s


def panel(s, x, y, w, h, heading, body, fill=PALE, size=24):
    block(s, x, y, w, h, fill, True)
    txt(s, x+.32, y+.23, w-.64, .57, heading, 26, True)
    txt(s, x+.32, y+.86, w-.64, h-1.06, body, size)


def picture(s, path, x, y, w, h, caption):
    if path and path.is_file():
        with Image.open(path) as im:
            scale = min(w/im.width, h/im.height)
            a, b = im.width*scale, im.height*scale
        s.shapes.add_picture(str(path), u(x+(w-a)/2), u(y+(h-b)/2), u(a), u(b))
    else:
        block(s, x, y, w, h, PALE, True)
        txt(s, x+.3, y, w-.6, h, caption, 24, True, BLUE, "center")


def table(s, rows, widths, y, height, size=21):
    body = s.shapes.add_table(len(rows), len(widths), u(1), u(y), u(sum(widths)), u(height)).table
    for i, width in enumerate(widths):
        body.columns[i].width = u(width)
    for k, row in enumerate(rows):
        for j, value in enumerate(row):
            c = body.cell(k, j)
            c.fill.solid()
            c.fill.fore_color.rgb = color(NAVY if k == 0 else PALE if k%2 else WHITE)
            c.margin_left = c.margin_right = u(.08)
            c.margin_top = c.margin_bottom = 0
            c.vertical_anchor = MSO_ANCHOR.MIDDLE
            c.text = str(value)
            for p in c.text_frame.paragraphs:
                p.alignment = PP_ALIGN.CENTER if j != 1 else PP_ALIGN.LEFT
                p.font.name = "Arial"
                p.font.bold = k == 0 or j == 1
                p.font.size = Pt(size)
                p.font.color.rgb = color(WHITE if k == 0 else NAVY)


def get_csv(filename):
    path = OUT / filename
    if path.exists():
        with path.open(encoding="utf-8") as f:
            return list(csv.DictReader(f))
    return []


def build():
    a = json.loads(Path("analisis.json").read_text(encoding="utf-8-sig"))
    prs = Presentation(ROOT / "master_IF.pptx")
    prs.core_properties.title = "Image Inpainting • Track I"
    prs.core_properties.author = NAME
    summary = get_csv("ringkasan.csv")
    votes_path = OUT / "suara.json"
    votes = json.loads(votes_path.read_text()) if votes_path.exists() else {}
    if len(a["kasus"]) != 3:
        raise ValueError("Tuliskan tiga kasus pada analisis.json.")
    ready = (summary and votes.get("responden", 0) >= 5 and all(a.values())
             and (OUT / a["contoh"] / "grid.png").is_file()
             and (OUT / "kolase_1.jpg").is_file() and (OUT / "ablation.png").is_file()
             and len({c["id"] for c in a["kasus"]}) == 3) and all(
        all(c.values()) and (OUT / c["id"] / "grid.png").exists() for c in a["kasus"])
    prs.core_properties.subject = "Hasil eksperimen" if ready else "Draf sebelum kelengkapan data"
    s = page(prs, layout=0)
    txt(s, 8, .9, 10.9, .54, "Institut Teknologi Sepuluh Nopember", 23, False, WHITE, "right", "Raleway")
    txt(s, 5.37, 4.05, 14.1, 1.7, "Image Inpainting", 69, True, WHITE, font="Raleway Black")
    txt(s, 5.89, 6.22, 8.3, .91, "Track I  •  Telea, LaMa dan MI-GAN", 26, True, NAVY, "center", "Raleway")
    txt(s, 8, 9.34, 10.9, .54, NAME, 24, True, WHITE, "right", "Raleway")
    txt(s, 8, 9.91, 10.9, .45, ID+"   •   EA234503 Visi Komputer", 20, False, WHITE, "right", "Raleway")
    if not ready:
        txt(s, 5.7, 7.65, 10, .55, "DRAF   /   Data atau analisis belum lengkap", 19, True, WHITE)

    s = page(prs, "Penugasan NRP 5054241044")
    for i, digit in enumerate(ID):
        x = 1 + 1.15*i
        block(s, x, 3.25, .97, 1.22, [NAVY,BLUE,GOLD][i-7] if i >= 7 else PALE, True)
        txt(s, x, 3.25, .97, 1.22, digit, 36, True, WHITE if i in (7,8) else NAVY, "center")
        if i >= 7:
            txt(s, x, 4.55, .97, .45, f"D{10-i}", 19, True, BLUE, "center")
    txt(s, 13, 3.18, 6, 1.53, "Seberapa baik tiga metode memulihkan area yang hilang?", 27, True)
    for i, (title,body) in enumerate([
        ("D1 = 4   •   Genap", "Track I menguji inpainting. Telea menjadi acuan klasik dan LaMa menjadi acuan deep learning."),
        ("D2 = 4   •   4 mod 3 = 1", "Pembanding ketiga harus berupa model deep learning lain. Pilihan saya adalah MI-GAN."),
        ("D3 = 0   •   0 mod 3 = 0", "Persegi di tengah menutup 10%, 25% atau 40% dari luas foto. Semua metode menerima mask yang sama.")]):
        panel(s, 1+i*6.1, 5.62, 5.8, 4.04, title, body, CREAM if i==2 else PALE, 23)

    s = page(prs, "Foto lingkungan dan bukti pemotretan", 8)
    if (OUT / "kolase_1.jpg").exists():
        picture(s, OUT / "kolase_1.jpg", 1, 3.2, 12.0, 6.8, "")
    else:
        for i in range(10):
            for j in range(2):
                x,y = 1+2.39*(i%5), 3.28+3.41*(i//5)+1.59*j
                block(s,x,y,2.29,1.48, CREAM if j else PALE, True)
                txt(s,x,y,2.29,1.48,f"{i+1:02}"+("B" if j else "A"),25,True,NAVY,"center")
    txt(s, 13.42, 3.32, 5.55, .7, "A   •   Foto acuan", 26, True, BLUE)
    txt(s, 13.42, 4.05, 5.55, 1.22, "Foto utuh sebelum mask diterapkan. Simpan EXIF asli.", 23)
    txt(s, 13.42, 5.66, 5.55, .7, "B   •   Bukti NRP", 26, True, BLUE)
    txt(s, 13.42, 6.34, 5.55, 1.23, "Lokasi sama dengan kertas berisi NRP dan tanggal.", 23)
    panel(s, 13.25, 7.98, 5.72, 2.03, "Kondisi sulit", a["data"] or "Dua tekstur dan satu struktur yang terpotong mask besar.", CREAM, 19)

    s = page(prs, "Hipotesis sebelum eksperimen")
    for i, (label,body) in enumerate([
        ("H1   /   Mask 40%", "LaMa diprediksi memiliki LPIPS mask terendah. Konvolusi Fourier dapat menghubungkan pola dari kedua sisi lubang."),
        ("H2   /   Tekstur 25%", "Pada foto 01 dan 02, LPIPS mask MI-GAN diprediksi lebih rendah daripada Telea karena pelatihan adversarial mendorong detail tekstur."),
        ("H3   /   Luas mask", "SSIM mask Telea diprediksi turun dari 10% ke 40%. Semakin luas lubang, semakin jauh pusatnya dari piksel asli.")]):
        y=3.3+i*2.02
        block(s,1,y,18,1.8,PALE if i!=1 else CREAM,True)
        txt(s,1.31,y,4.8,1.8,label,25,True)
        txt(s,6.25,y,12.35,1.8,body,22)
    txt(s,1,9.57,18,.5,"HIPOTESIS.md    /    15 Desember 2026    /    commit 0ee8ec1",20,True,BLUE)

    s = page(prs, "Dari foto utuh ke rekonstruksi")
    for i, pct in enumerate([10,25,40]):
        x=1+i*3.46
        block(s,x,3.36,3,3,PALE)
        side=3*(pct/100)**.5
        block(s,x+(3-side)/2,3.36+(3-side)/2,side,side,NAVY)
        txt(s,x,6.52,3,.6,f"{pct}%   •   {round(512*(pct/100)**.5)} px",20,True,NAVY,"center")
    panel(s,11.44,3.32,7.55,3.77,"Geometri mask",
          "Potong tengah foto menjadi persegi, lalu skalakan ke 512 × 512 px. Untuk proporsi luas p, sisi mask adalah pembulatan 512 √p.",PALE,23)
    block(s,1,7.6,18,2.33,CREAM,True)
    txt(s,1.4,7.8,8.2,.78,"X = (1 − M) ⊙ I",32,True)
    txt(s,1.4,8.68,8.2,.93,"M bernilai 1 pada bagian hilang. Hapus piksel tersebut dari foto I.",20)
    txt(s,9.88,7.8,8.65,.78,"Y = X + M ⊙ f(X, M)",32,True)
    txt(s,9.88,8.68,8.65,.93,"Ambil prediksi f hanya di dalam mask. Pertahankan piksel lain persis seperti semula.",20)

    s = page(prs, "Bagaimana ketiga metode mengisi lubang?")
    for i,(name,subtitle,body) in enumerate([
        ("Telea","Fast marching","Isi dari tepi menuju pusat. Piksel tetangga yang sudah diketahui menyumbang nilai dan gradien dengan bobot menurut jarak dan arah. Radius utama 3 px."),
        ("LaMa","Konteks global","Blok Fast Fourier Convolution memadukan fitur lokal dan global. Pelatihan menggunakan mask besar dan perceptual loss dengan medan reseptif luas."),
        ("MI-GAN","Generator ringan","Encoder dan decoder memakai konvolusi depthwise separable dan skip connection. Cabang RGB bertahap belajar dari model guru melalui distilasi dan sinyal adversarial.")]):
        x=1+6.08*i
        block(s,x,3.33,5.83,5.45,CREAM if i==2 else PALE,True)
        txt(s,x+.32,3.57,5.22,.7,name,32,True)
        txt(s,x+.32,4.37,5.22,.61,subtitle,23,True,BLUE)
        txt(s,x+.32,5.12,5.22,3.38,body,21)
    txt(s,1,9.03,18,1.05,"Loss L2 memberi penalti pada selisih piksel. Loss adversarial menilai realisme. Foto asli tetap diperlukan untuk mengukur ketepatan rekonstruksi.",23,True)

    s = page(prs, "Ketepatan rekonstruksi dan waktu proses", 8)
    header = ["Luas", "Metode", "PSNR M", "SSIM M", "LPIPS M", "PSNR F", "SSIM F", "LPIPS F", "Detik"]
    if summary:
        fields = ["psnr_mask","ssim_mask","lpips_mask","psnr_full","ssim_full","lpips_full","detik"]
        rows = [[r["persen"]+"%", r["metode"], *[f"{float(r[k]):.3f}" for k in fields]] for r in summary]
        hardware = "   •   ".join(dict.fromkeys(r["perangkat"] for r in summary))
        label = f"Rerata {summary[0]['n']} foto   /   " + hardware
    else:
        rows = [[f"{p}%", m, *(["–"]*7)] for p in [10,25,40] for m in ["Telea","LaMa","MI-GAN"]]
        label = "Pengukuran menunggu data personal dan pencatatan perangkat."
    table(s,[header]+rows,[1.45,2.4,2.15,2.05,2.1,2.15,2.05,2.1,1.55],3.18,5.43,19)
    txt(s,1,8.78,18,.57,"M = wilayah mask   •   F = seluruh foto   •   PSNR (dB) ↑    SSIM ↑    LPIPS ↓    Waktu ↓",20,True)
    txt(s,1,9.41,18,.67,label,17,False,BLUE)

    s = page(prs, "Rekonstruksi dan detail batas mask", 8)
    example = a["contoh"]
    if (OUT / example / "grid.png").exists():
        picture(s, OUT / example / "grid.png", 1,3.18,13.2,6.78,"")
    else:
        for i, method in enumerate(["Masukan","Telea","LaMa","MI-GAN","Acuan"]):
            x=1+2.63*i
            txt(s,x,3.36,2.49,.61,method,21,True,NAVY,"center")
            for j in range(2):
                block(s,x,4.14+j*2.7,2.49,2.49,PALE if not j else CREAM)
                txt(s,x,4.14+j*2.7,2.49,2.49,"Foto" if not j else "Zoom",18,True,BLUE,"center")
    txt(s,14.58,3.38,4.4,.78,"Foto "+example.replace("_","   •   ")+"%",26,True)
    txt(s,14.58,4.24,4.4,1.7,"Baris kedua memperbesar bagian dalam kotak kuning pada setiap foto.",21)
    n=votes.get("responden",0)
    body=(f"{n} responden\n"+"\n".join(f"{m}   {votes[m]} suara" for m in ["Telea","LaMa","MI-GAN"])) if n else "Menunggu pilihan dari sedikitnya lima responden. Urutan foto dan metode diacak."
    panel(s,14.38,6.34,4.59,3.42,"Uji realisme",body,CREAM,20)

    s = page(prs, "Ablation radius Telea pada mask 25%")
    if (OUT / "ablation.png").exists():
        picture(s, OUT / "ablation.png",1,3.1,18,4.87,"")
    else:
        for i,radius in enumerate([1,3,5,9]):
            x=1+i*4.57
            block(s,x,3.45,4.25,3.18,PALE,True)
            for j in range(3):
                d=(j+1)*.15+radius*.11
                ring=s.shapes.add_shape(MSO_SHAPE.OVAL,u(x+2.125-d/2),u(4.7-d/2),u(d),u(d))
                ring.fill.background()
                ring.line.color.rgb=color(BLUE)
                ring.line.width=Pt(2)
                ring.shadow.inherit=False
            txt(s,x,5.57,4.25,.71,f"r = {radius} px",25,True,NAVY,"center")
        txt(s,1,6.89,18,.69,"Rancangan uji   /   Foto dan mask tetap. Ukur rerata PSNR, SSIM, serta LPIPS di dalam mask.",22,True)
    panel(s,1,8.08,18,1.98,"Interpretasi",a["ablation"] or "Menunggu grafik hasil pengukuran pada empat radius.",CREAM,20)

    s = page(prs,"Perbandingan hipotesis dengan hasil",10)
    table(s,[["Uji","Prediksi awal","Hasil, keputusan dan alasan"],
             ["H1","LPIPS LaMa terendah pada 40%.",a["H1"] or "Belum dinilai."],
             ["H2","LPIPS MI-GAN di bawah Telea pada tekstur 25%.",a["H2"] or "Belum dinilai."],
             ["H3","SSIM Telea turun dari 10% ke 40%.",a["H3"] or "Belum dinilai."]],
          [1.4,6.2,10.4],3.29,6.2,22)

    for index,group in enumerate([a["kasus"][:1],a["kasus"][1:]]):
        s = page(prs, "Kasus gagal 1" if not index else "Kasus gagal 2 dan 3",8)
        for i,c in enumerate(group):
            num = i+1+index
            y = 3.17+i*3.54
            h = 6.78 if not index else 3.28
            path = OUT / c["id"] / "grid.png" if c["id"] else None
            picture(s,path,1,y,10.44 if not index else 7.7,h,f"Kasus {num}   /   Foto dan zoom\nMenunggu pemilihan kasus")
            x = 11.81 if not index else 9.03
            title = (c["id"].replace("_", "   •   ")+"%   /   "+c["metode"]) if c["id"] else f"Kasus {num}"
            txt(s,x,y,19-x,.61,title,24,True,BLUE)
            txt(s,x,y+.68,19-x,(h-.73)/2,"Penyebab   •   "+(c["penyebab"] or "Belum dianalisis."),21)
            txt(s,x,y+.68+(h-.73)/2,19-x,(h-.73)/2,"Perbaikan   •   "+(c["perbaikan"] or "Belum ditentukan."),21)

    s = page(prs,"Deklarasi penggunaan AI")
    for i, (head,body) in enumerate([
        ("Alat dan tujuan", "OpenAI Codex membantu memahami brief, menyusun kode, menguji alur, merumuskan prediksi awal dan menata presentasi."),
        ("Ruang lingkup", "Prompt meminta penjelasan NRP 044, kode, berkas repo, logbook dan PPT. Rincian kontribusi tersedia di AI_DECLARATION.md."),
        ("Pemeriksaan", a["revisi_ai"] or "Catatan verifikasi dan revisi pribadi masih perlu dilengkapi."),
        ("Pekerjaan mandiri","Foto pribadi, pilihan responden, analisis tiga kasus gagal dan penilaian hipotesis harus berasal dari pekerjaan mahasiswa dan responden.")]):
        panel(s,1+(i%2)*9.11,3.26+(i//2)*3.47,8.85,3.18,head,body,CREAM if i==2 else PALE,21)

    s = page(prs,layout=12)
    txt(s,2.87,1.97,14.6,1.09,"Kesimpulan dan etika",40,True,GOLD,font="Raleway Black")
    txt(s,2.87,3.25,14.53,1.7,a["kesimpulan"] or "Kesimpulan menunggu hasil eksperimen pada foto asli dan penilaian responden.",27,True,WHITE)
    txt(s,2.87,5.17,14.53,1.34,"Beri label pada foto hasil rekonstruksi. Jaga izin subjek dan privasi lokasi. Isi model merupakan perkiraan dan tidak dapat dijadikan bukti kejadian.",23,False,WHITE)
    txt(s,2.87,6.84,14.53,.64,"Referensi",25,True,GOLD)
    txt(s,2.87,7.64,14.53,2.03,"Telea (2004)  •  Fast Marching Method     /     Suvorov dkk. (2022)  •  LaMa\nSargsyan dkk. (2023)  •  MI-GAN     /     Zhang dkk. (2018)  •  LPIPS\nWang dkk. (2004)  •  SSIM     /     A. Yuniarti  •  Image Inpainting, kuliah 15",20,False,WHITE)
    txt(s,10.6,10.64,8.3,.48,"Institut Teknologi Sepuluh Nopember",19,False,WHITE,"right","Raleway")
    path = ROOT / (STEM+".pptx")
    prs.save(path)
    print("Presentasi",path, "•", "Periksa isi akhir" if ready else "Draf")
    return path


def pdf(path):
    if __import__("sys").platform != "win32":
        subprocess.run(["soffice","--headless","--convert-to","pdf","--outdir",str(ROOT),str(path)],check=True)
        return
    import win32com.client
    app = win32com.client.Dispatch("PowerPoint.Application")
    deck = app.Presentations.Open(str(path.resolve()), ReadOnly=True, WithWindow=False)
    try:
        deck.SaveAs(str(path.with_suffix(".pdf").resolve()), 32)
    finally:
        deck.Close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--pptx-only", action="store_true")
    args = parser.parse_args()
    path = build()
    if not args.pptx_only:
        pdf(path)
