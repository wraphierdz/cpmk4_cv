"""Uji teknis terisolasi. Tidak membaca atau menulis data eksperimen."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import numpy as np

from foto import check
from inpainting import METHODS, Pipeline, square_mask
from run_all import summarize
from survei import make_survey, tally


class Tests(unittest.TestCase):
    def test_mask(self):
        for area, side in [(10, 162), (25, 256), (40, 324)]:
            mask = square_mask(area)
            self.assertEqual(mask.sum(), side**2)
            self.assertLess(abs(mask.mean() - area/100), .001)
            self.assertTrue(np.array_equal(mask, mask[::-1, ::-1]))

    def test_no_leak(self):
        pipe = Pipeline("cpu", ["Telea"])
        x = np.random.default_rng(2).integers(256, size=(64,64,3), dtype=np.uint8)
        m = square_mask(25,64)
        altered = x.copy()
        altered[m] = 255 - x[m]
        a = pipe.run("Telea", x, m)[0]
        b = pipe.run("Telea", altered, m)[0]
        np.testing.assert_array_equal(a, b)
        np.testing.assert_array_equal(x[~m], a[~m])
        for invalid in (m & False, m | True):
            with self.assertRaises(ValueError):
                pipe.run("Telea", x, invalid)

    def test_empty_dataset(self):
        with TemporaryDirectory() as td:
            with self.assertRaises(ValueError):
                check(Path(td))

    def test_summary(self):
        rows = []
        for radius in (1,3,5,9):
            for v in (1,3):
                rows.append(dict(persen=25, metode="Telea", radius=radius, perangkat="cpu",
                                 detik=v, psnr_mask=v, ssim_mask=v, lpips_mask=v,
                                 psnr_full=v, ssim_full=v, lpips_full=v))
        table = summarize(rows)
        self.assertEqual(len(table), 4)
        self.assertTrue(all(r["n"] == 2 and r["detik"] == 2 for r in table))

    def test_vote_mapping(self):
        with TemporaryDirectory() as td:
            out = Path(td)
            dest = out / "01_10"
            dest.mkdir()
            for name in METHODS:
                (dest / (name+".png")).write_bytes(name.encode())
            make_survey(out, ["01"])
            key = json.loads((out / "kunci.json").read_text())
            file = out / "test.csv"
            file.write_text("responden,versi,soal,pilihan\nR01,"+key["versi"]+",1,B")
            report = tally(out, out)
            self.assertEqual(report[key["keys"]["R01"][0][2]], 1)
            (out/"copy.csv").write_bytes(file.read_bytes())
            with self.assertRaises(ValueError):
                tally(out, out)


if __name__ == "__main__":
    unittest.main()
