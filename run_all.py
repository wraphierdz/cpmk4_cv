"""Jalankan dari direktori repo. Lihat python run_all.py --help."""
import argparse
import csv
from pathlib import Path
from statistics import mean
import sys

import cv2
import numpy as np
from PIL import Image

from foto import RAW, check, collage, grid, import_pairs, read, reference
from inpainting import METHODS, SIZE, Metrics, Pipeline, hardware, square_mask
from survei import make_survey, tally

RATIOS = (10, 25, 40)
RADII = (1, 3, 5, 9)
OUT = Path("outputs")


def save_csv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)


def summarize(rows):
    result = []
    groups = {}
    for r in rows:
        key = r["persen"], r["metode"], r["radius"]
        groups.setdefault(key, []).append(r)
    for (ratio, name, value), group in groups.items():
        row = dict(persen=ratio, metode=name, radius=value, n=len(group),
                   perangkat=group[0]["perangkat"])
        for field in ["psnr_mask", "ssim_mask", "lpips_mask",
                      "psnr_full", "ssim_full", "lpips_full", "detik"]:
            row[field] = mean(r[field] for r in group)
        result.append(row)
    return result


def plot(rows, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    rows = sorted(rows, key=lambda item: item["radius"])
    fig, axes = plt.subplots(1, 3, figsize=(14, 4.5), layout="constrained")
    for ax, key, name in zip(axes, ("psnr_mask", "ssim_mask", "lpips_mask"),
                             ("PSNR (dB) ↑", "SSIM ↑", "LPIPS ↓")):
        y = [row[key] for row in rows]
        ax.plot(RADII, y, color="#117abd", linewidth=3, marker="o", markersize=9)
        ax.set_xticks(RADII)
        ax.set_title(name, color="#182d55", weight="bold", fontsize=16)
        ax.set_xlabel("Radius Telea (px)", fontsize=13)
        ax.grid(axis="y", alpha=0.2)
        ax.margins(x=0.14, y=0.25)
        for x, v in zip(RADII, y):
            ax.annotate(f"{v:.4f}", (x, v), xytext=(0, 10), textcoords="offset points",
                        ha="center", color="#182d55", fontsize=11)
    fig.savefig(path, dpi=150)
    plt.close(fig)


def experiment(pairs, device, out=OUT, respondents=5):
    pipe = Pipeline(device)
    metrics = Metrics(pipe.device)
    # Pemuatan dan pemanasan TorchScript tidak masuk waktu per citra.
    for name in METHODS:
        pipe.run(name, np.zeros((SIZE, SIZE, 3), np.uint8), square_mask(25))
    main, extra = [], []
    for clean, _ in pairs:
        gt = reference(clean)
        for ratio in RATIOS:
            case = f"{clean.stem}_{ratio}"
            print("Proses", case, flush=True)
            dest = out / case
            dest.mkdir(exist_ok=True, parents=True)
            mask = square_mask(ratio)
            damaged = gt.copy()
            damaged[mask] = 0
            Image.fromarray(mask).save(dest / "mask.png")
            images = {"Masukan": damaged}
            configs = [(m, 3) for m in METHODS]
            if ratio == 25:
                configs.extend(("Telea", r) for r in RADII if r != 3)
            for name, radius in configs:
                result, elapsed, target = pipe.run(name, damaged, mask, radius)
                row = dict(foto=clean.stem, persen=ratio, persen_aktual=100 * mask.mean(),
                           metode=name, radius=radius if name == "Telea" else "",
                           detik=elapsed, perangkat=target + " / " + hardware(target),
                           **metrics.measure(gt, result, mask))
                if radius == 3:
                    main.append(row)
                    images[name] = result
                else:
                    Image.fromarray(result).save(dest / f"Telea_r{radius}.png")
                if ratio == 25 and name == "Telea":
                    extra.append(row)
            images["Acuan"] = gt
            for name, img in images.items():
                Image.fromarray(img).save(dest / f"{name}.png")
            grid(images, mask, dest / "grid.png")
    save_csv(out / "metrik.csv", main)
    save_csv(out / "ringkasan.csv", summarize(main))
    save_csv(out / "ablation.csv", extra)
    summary = sorted(summarize(extra), key=lambda r: r["radius"])
    save_csv(out / "ablation_rerata.csv", summary)
    plot(summary, out / "ablation.png")
    make_survey(out, [p.stem for p, _ in pairs], respondents)


def demo(args):
    """Mask putih berarti hilang. Letterbox menjaga rasio sisi citra dosen."""
    image = np.asarray(read(args.image))
    original_mask = np.asarray(read(args.mask, "L")) > 127
    if args.invert:
        original_mask = ~original_mask
    h, w = image.shape[:2]
    if original_mask.shape != (h, w):
        raise ValueError("Resolusi foto dan mask harus sama setelah orientasi EXIF.")
    scale = SIZE / max(h, w)
    nh, nw = max(1, round(h * scale)), max(1, round(w * scale))
    top, left = (SIZE-nh)//2, (SIZE-nw)//2
    roi = np.s_[top:top+nh, left:left+nw]
    x = np.zeros((SIZE, SIZE, 3), np.uint8)
    mask = np.zeros((SIZE, SIZE), bool)
    damaged = image.copy()
    damaged[original_mask] = 0
    x[roi] = cv2.resize(damaged, (nw, nh), interpolation=cv2.INTER_AREA)
    mask[roi] = cv2.resize(original_mask.astype(np.float32), (nw, nh),
                           interpolation=cv2.INTER_AREA) > 0
    if not mask[roi].any() or mask[roi].all():
        raise ValueError("Mask kosong atau menutupi seluruh area. Cek polaritas mask.")
    names = METHODS if args.method == "all" else [args.method]
    pipe = Pipeline(args.device, names)
    dest = Path("demo") / f"{args.image.stem}_{args.mask.stem}_{args.method}_r{args.radius}"
    dest.mkdir(exist_ok=True, parents=True)
    images = {"Masukan": damaged}
    for name in names:
        result, elapsed, target = pipe.run(name, x, mask, args.radius)
        full = cv2.resize(result[roi], (w, h), interpolation=cv2.INTER_CUBIC)
        images[name] = np.where(original_mask[..., None], full, image)
        print(f"{name} {elapsed:.3f} s / {hardware(target)}")
    for name, im in images.items():
        Image.fromarray(im).save(dest / f"{name}.png")
    grid(images, original_mask, dest / "grid.png")
    print((dest / "grid.png").resolve())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--image", type=Path, help="foto demo")
    parser.add_argument("--mask", type=Path, help="mask demo putih pada area hilang")
    parser.add_argument("--invert", action="store_true", help="balik mask demo")
    parser.add_argument("--method", choices=["all", *METHODS], default="all")
    parser.add_argument("--radius", type=int, default=3, help="radius Telea untuk demo")
    parser.add_argument("--device", choices=["auto", "cpu", "cuda"], default="auto")
    parser.add_argument("--check", action="store_true", help="cek data dan buat kolase saja")
    parser.add_argument("--rekap", action="store_true", help="hitung suara tanpa inferensi")
    parser.add_argument("--responden", type=int, default=5)
    parser.add_argument("--impor", type=Path, help="urutkan isi folder berdasarkan EXIF")
    parser.add_argument("--salin", action="store_true", help="salin hasil --impor ke data/raw")
    args = parser.parse_args()
    if args.impor:
        return import_pairs(args.impor, args.salin)
    if args.image or args.mask:
        if not args.image or not args.mask or args.radius < 1:
            parser.error("Demo membutuhkan --image, --mask dan radius positif.")
        return demo(args)
    if args.rekap:
        return tally(OUT)
    if args.method != "all" or args.radius != 3 or args.invert:
        parser.error("Gunakan opsi metode, radius atau invert bersama --image dan --mask.")
    if args.responden < 5:
        parser.error("Siapkan minimal 5 responden.")
    pairs, info = check(RAW)
    OUT.mkdir(exist_ok=True)
    save_csv(OUT / "exif.csv", info)
    collage(pairs, OUT)
    print(len(pairs), "pasang foto. Periksa kertas dan isi foto di outputs/kolase_1.jpg.")
    if not args.check:
        experiment(pairs, args.device, OUT, args.responden)
        tally(OUT)
        print("Hasil tersedia di outputs/. Jalankan python presentasi.py untuk memperbarui slide.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        sys.exit(f"Periksa input: {exc}")
