"""RGB uint8 untuk foto. Mask boolean bernilai True pada piksel hilang."""
import math
import platform
import random
from time import perf_counter

import cv2
import numpy as np
import torch

from download_models import WEIGHTS, fetch

SIZE = 512
METHODS = ("Telea", "LaMa", "MI-GAN")
SEED = 1044


def setup(device):
    random.seed(SEED)
    np.random.seed(SEED)
    torch.manual_seed(SEED)
    torch.set_num_threads(min(6, torch.get_num_threads()))
    torch.backends.cudnn.benchmark = False
    torch.backends.cudnn.deterministic = True
    if device == "auto":
        return "cuda" if torch.cuda.is_available() else "cpu"
    if device == "cuda" and not torch.cuda.is_available():
        raise ValueError("CUDA tidak tersedia. Gunakan --device cpu.")
    return device


def hardware(device):
    if device == "cuda":
        return torch.cuda.get_device_name(0)
    return platform.processor() or platform.machine()


def square_mask(percent, size=SIZE):
    side = round(size * math.sqrt(percent / 100))
    if not 0 < side < size:
        raise ValueError("Ukuran mask tidak valid.")
    start = (size - side) // 2
    mask = np.zeros((size, size), dtype=bool)
    mask[start:start + side, start:start + side] = True
    return mask


def telea(damaged, mask, radius):
    binary = mask.astype(np.uint8) * 255
    return cv2.inpaint(damaged, binary, radius, cv2.INPAINT_TELEA)


def tensor(image, device):
    return torch.from_numpy(image.copy()).permute(2, 0, 1)[None].to(device).float() / 255


class Pipeline:
    def __init__(self, device, methods=METHODS):
        self.device = setup(device)
        self.models = {}
        for name in methods:
            if name != "Telea":
                self.models[name] = torch.jit.load(str(fetch(name)), map_location=self.device).eval()

    @torch.inference_mode()
    def deep(self, name, damaged, mask):
        x = tensor(damaged, self.device)
        m = torch.from_numpy(mask)[None, None].to(self.device).float()
        model = self.models[name]
        if name == "LaMa":
            pred = model(x, m)
        else:
            # Konvensi MI-GAN. Kanal pertama +0,5 untuk konteks dan -0,5 untuk lubang.
            rgb = (2 * x - 1) * (1 - m)
            pred = (model(torch.cat([0.5 - m, rgb], dim=1)) + 1) / 2
        return pred[0].permute(1, 2, 0).mul(255).round().clamp(0, 255).byte().cpu().numpy()

    def run(self, name, image, mask, radius=3):
        if not mask.any() or mask.all():
            raise ValueError("Mask harus memuat bagian hilang dan bagian yang diketahui.")
        damaged = image.copy()
        damaged[mask] = 0
        target = "cpu" if name == "Telea" else self.device
        if target == "cuda":
            torch.cuda.synchronize()
        start = perf_counter()
        if name == "Telea":
            pred = telea(damaged, mask, radius)
        else:
            pred = self.deep(name, damaged, mask)
        result = np.where(mask[..., None], pred, damaged)
        if target == "cuda":
            torch.cuda.synchronize()
        return result, perf_counter() - start, target


class Metrics:
    def __init__(self, device):
        import lpips
        fetch("LPIPS")
        torch.hub.set_dir(str(WEIGHTS / "hub"))
        self.device = device
        self.lpips = lpips.LPIPS(net="squeeze", spatial=True, verbose=False).to(device).eval()

    @torch.inference_mode()
    def measure(self, gt, result, mask):
        from skimage.metrics import structural_similarity
        error = (gt.astype(np.float64) - result) ** 2
        _, similarity = structural_similarity(gt, result, data_range=255, full=True,
                                              channel_axis=2, win_size=7)
        a, b = [tensor(im, self.device) * 2 - 1 for im in (gt, result)]
        distance = self.lpips(a, b)[0, 0].cpu().numpy()
        values = {}
        for region, selection in [("mask", mask), ("full", np.s_[:, :])]:
            mse = error[selection].mean()
            values["psnr_" + region] = 10 * math.log10(255**2 / mse) if mse else math.inf
            values["ssim_" + region] = float(similarity[selection].mean())
            values["lpips_" + region] = float(distance[selection].mean())
        return values
