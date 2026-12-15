"""Survei lokal. Hanya hasil rekonstruksi yang masuk ke HTML responden."""
import base64
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import random
import re

from inpainting import METHODS, SEED

HTML = """<!doctype html><html lang="id"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Uji realisme foto</title>
<style>
body{background:#eff4fa;color:#182d55;font:18px system-ui;margin:4vw auto;width:94%}
main{display:flex;gap:1vw}button{background:#fff;border:3px solid transparent;
font:bold 20px system-ui;color:#182d55;padding:8px;cursor:pointer;border-radius:8px}
button:hover,button:focus{border-color:#147cc1}img{width:100%;display:block}
#save{background:#ffbd19;padding:16px} @media(max-width:650px){main{display:grid}}
</style>
<h1>Foto mana yang paling realistis?</h1>
<p>Pilih satu foto per baris soal. Perhatikan tekstur dan garis di tengah foto.</p>
<h3 id="step"></h3><main></main><button id="save" hidden>Simpan jawaban CSV</button>
<script>
const data=__DATA__, answer=[], panel=document.querySelector('main'),
label=document.getElementById('step'), save=document.getElementById('save');
function show(){
 panel.replaceChildren();
 const i=answer.length;
 if(i===data.length){
  label.textContent='Terima kasih. Simpan berkas jawaban satu kali.';
  save.hidden=false;return;
 }
 label.textContent='Soal '+(i+1)+' dari '+data.length;
 data[i].forEach((url,j)=>{
  const b=document.createElement('button'), img=document.createElement('img');
  img.src='data:image/png;base64,'+url;
  b.append(img,'ABC'[j]);
  b.onclick=()=>{answer.push([i+1,'ABC'[j]]);show()};
  panel.append(b);
 });
}
save.onclick=()=>{
 const csv='responden,versi,soal,pilihan'+String.fromCharCode(10)+
 answer.map(r=>'__ID__,__HASH__,'+r.join(',')).join(String.fromCharCode(10));
 const a=document.createElement('a');
 a.href=URL.createObjectURL(new Blob([csv],{type:'text/csv'}));
 a.download='__ID__.csv';a.click();
};
show();
</script></html>"""


def make_survey(out, ids, n=5):
    folder = out / "survei"
    folder.mkdir(exist_ok=True)
    cases = [f"{key}_{(10, 25, 40)[i % 3]}" for i, key in enumerate(ids)]
    pictures = {(case, m): base64.b64encode((out / case / (m+".png")).read_bytes()).decode()
                for case in cases for m in METHODS}
    version = hashlib.sha256("".join(pictures.values()).encode()).hexdigest()[:12]
    keys = {}
    for n_id in range(1, n+1):
        code = f"R{n_id:02}"
        rng = random.Random(SEED + n_id)
        questions = []
        keys[code] = []
        for case in rng.sample(cases, len(cases)):
            order = rng.sample(METHODS, 3)
            questions.append([pictures[case, m] for m in order])
            keys[code].append([case, *order])
        page = HTML.replace("__ID__", code).replace("__HASH__", version)
        (folder / f"{code}.html").write_text(page.replace("__DATA__", json.dumps(questions)),
                                            encoding="utf-8")
    (out / "kunci.json").write_text(json.dumps(dict(versi=version, keys=keys), indent=2))


def tally(out, folder=Path("data/suara")):
    key = json.loads((out / "kunci.json").read_text())
    votes, seen = Counter(), set()
    for path in sorted(folder.glob("*.csv")):
        with path.open(encoding="utf-8-sig", newline="") as f:
            rows = list(csv.DictReader(f))
        code = rows[0].get("responden") if rows else None
        if code not in key["keys"] or code in seen:
            raise ValueError(f"Identitas responden ganda atau tidak dikenal di {path}.")
        seen.add(code)
        questions = key["keys"][code]
        if len(rows) != len(questions):
            raise ValueError(f"Jawaban belum lengkap di {path}.")
        for i, (row, question) in enumerate(zip(rows, questions), 1):
            if (row.get("versi") != key["versi"] or row.get("soal") != str(i)
                    or row.get("responden") != code or not re.fullmatch("[ABC]", row.get("pilihan", ""))):
                raise ValueError(f"Periksa versi gambar atau jawaban {path}, nomor {i}.")
            votes[question[1 + "ABC".index(row["pilihan"])]] += 1
    report = {"responden": len(seen), **{m: votes[m] for m in METHODS}}
    (out / "suara.json").write_text(json.dumps(report, indent=2))
    print("Rekap suara", report)
    if len(seen) < 5:
        print("Belum memenuhi syarat 5 responden.")
    return report
