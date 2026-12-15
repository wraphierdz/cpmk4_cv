"""Unduh bobot yang diperlukan dan periksa SHA-256 sebelum pemuatan."""
import hashlib
from pathlib import Path
from urllib.request import urlretrieve

WEIGHTS = Path(__file__).resolve().parent / "weights"
FILES = {
    "LaMa": ("big-lama.pt",
             "https://github.com/Sanster/models/releases/download/add_big_lama/big-lama.pt",
             "344c77bbcb158f17dd143070d1e789f38a66c04202311ae3a258ef66667a9ea9"),
    "MI-GAN": ("migan_traced.pt",
               "https://github.com/Sanster/models/releases/download/migan/migan_traced.pt",
               "038b82d90416f1d1af232486d76d07665aecdd988e0f16090b1e11a61820b800"),
    "LPIPS": ("hub/checkpoints/squeezenet1_1-b8a52dc0.pth",
              "https://download.pytorch.org/models/squeezenet1_1-b8a52dc0.pth",
              "b8a52dc049b60e4b6ab68ad0df457362afab8b6304b2febdc1650a5dab4d7e7b"),
}


def fetch(name):
    filename, url, expected = FILES[name]
    path = WEIGHTS / filename
    path.parent.mkdir(exist_ok=True, parents=True)
    source = path
    if not path.exists():
        print("Mengunduh", name, flush=True)
        source = path.with_suffix(".part")
        urlretrieve(url, source)
    with source.open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != expected:
            raise ValueError(f"Checksum {source} salah. Pindahkan file lalu coba lagi.")
    if source != path:
        source.replace(path)
    return path


if __name__ == "__main__":
    for model in FILES:
        print(fetch(model))
