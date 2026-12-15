"""Validasi pasangan foto asli serta buat kolase dan grid untuk laporan."""
from hashlib import sha256
from pathlib import Path
import re
import shutil

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps
import pi_heif

pi_heif.register_heif_opener()
EXT = {".jpg", ".jpeg", ".heif", ".heic", ".png", ".tif", ".tiff"}
RAW = Path("data/raw")


def metadata(path):
    with Image.open(path) as im:
        exif = im.getexif()
        taken = exif.get_ifd(34665).get(36867) or exif.get(36867) or exif.get(306)
        if not taken:
            raise ValueError(f"{path} tidak memiliki tanggal EXIF. Periksa file asli kamera.")
        return {"file": path.name, "waktu": str(taken), "kamera": exif.get(272, ""),
                "lebar": im.width, "tinggi": im.height,
                "sha256": sha256(path.read_bytes()).hexdigest()}


def inputs(folder):
    return [p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in EXT
            and not p.stem.lower().startswith("ext_")]


def import_pairs(folder, confirm):
    files = sorted(inputs(folder), key=lambda f: (metadata(f)["waktu"], f.name))
    if len(files) < 20 or len(files) % 2:
        raise ValueError("Pilih folder dengan minimal 20 file dalam pasangan lengkap.")
    RAW.mkdir(parents=True, exist_ok=True)
    if inputs(RAW):
        raise ValueError("data/raw sudah berisi foto. Impor otomatis dibatalkan.")
    for i, path in enumerate(files):
        suffix = "_nrp" if i % 2 else ""
        target = RAW / f"{1 + i // 2:02}{suffix}{path.suffix.lower()}"
        print(f"{path.name} -> {target}")
        if confirm:
            shutil.copy2(path, target)
    if not confirm:
        print("Periksa urutan foto bersih lalu kertas. Tambahkan --salin jika cocok.")


def check(raw=RAW):
    files = {}
    for path in inputs(raw):
        key = path.stem.lower()
        if not re.fullmatch(r"[0-9]{2,}(_nrp)?", key) or key in files:
            raise ValueError(f"Nama ganda atau tidak sesuai format 01.jpg, 01_nrp.jpg: {path}")
        files[key] = path
    count = len(files) // 2
    if count < 10:
        raise ValueError(f"Baru ada {len(files)} file di {raw}. Siapkan 10 pasang foto. Baca FOTO.md.")
    pairs, info, seen = [], [], set()
    for i in range(1, count + 1):
        key = f"{i:02}"
        if key not in files or key + "_nrp" not in files:
            raise ValueError(f"Pasangan {key} dan {key}_nrp belum lengkap.")
        pair = files[key], files[key + "_nrp"]
        for path in pair:
            row = metadata(path)
            if row["sha256"] in seen:
                raise ValueError(f"File duplikat: {path}")
            seen.add(row["sha256"])
            info.append(row)
        pairs.append(pair)
    if len(info) != len(files):
        raise ValueError("Ada foto tanpa pasangan.")
    return pairs, info


def read(path, mode="RGB"):
    with Image.open(path) as im:
        return ImageOps.exif_transpose(im).convert(mode)


def reference(path):
    return np.asarray(ImageOps.fit(read(path), (512, 512), Image.Resampling.LANCZOS))


def font(n):
    try:
        return ImageFont.truetype("arialbd.ttf", n)
    except OSError:
        return ImageFont.load_default(size=n)


def collage(pairs, dest):
    for page, start in enumerate(range(0, len(pairs), 10)):
        canvas = Image.new("RGB", (5 * 360, 4 * 254), "white")
        for index, pair in enumerate(pairs[start:start + 10]):
            for offset, p in enumerate(pair):
                x, y = (index % 5) * 360, (index // 5 * 2 + offset) * 254
                im = ImageOps.contain(read(p), (352, 246))
                canvas.paste(im, (x + (360-im.width)//2, y + (254-im.height)//2))
                draw = ImageDraw.Draw(canvas)
                draw.rectangle((x, y, x+64, y+30), "#182d55")
                draw.text((x+5, y+3), p.stem.split("_")[0] + ("B" if offset else "A"),
                          font=font(21), fill="white")
        canvas.save(dest / f"kolase_{page+1}.jpg", quality=95)


def grid(images, mask, path):
    # Pilih pusat zoom yang sama pada tepi atas lubang untuk semua metode.
    ys, xs = np.where(mask)
    t = np.argmin((xs - xs.mean())**2 + (ys - ys.min())**2)
    x, y = int(xs[t]), int(ys[t])
    h, w = mask.shape
    side = max(1, min(h, w) // 4)
    x, y = min(max(x-side//2, 0), w-side), min(max(y-side//2, 0), h-side)
    sheet = Image.new("RGB", (420 * len(images), 884), "white")
    draw = ImageDraw.Draw(sheet)
    for i, (label, array) in enumerate(images.items()):
        left = i * 420
        draw.text((left + 210, 24), label, anchor="mm", font=font(28), fill="#182d55")
        im = Image.fromarray(array)
        patch = im.crop((x, y, x+side, y+side))
        ImageDraw.Draw(im).rectangle((x, y, x+side-1, y+side-1), outline="#ffb913",
                                     width=max(1, min(h,w)//170))
        full = ImageOps.contain(im, (412, 412))
        sheet.paste(full, (left+(420-full.width)//2, 48+(412-full.height)//2))
        sheet.paste(patch.resize((412, 412)), (left+4, 468))
    sheet.save(path)
