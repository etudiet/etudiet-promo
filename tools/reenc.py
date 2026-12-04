"""Réencode d'office les vidéos de plus de 20 Mo d'un lot [a,b) et les pousse
sur une branche orpheline b{a+1:04d}r (v/NNNN.mp4). Affiche les NNNN concernés.
Usage : python3 reenc.py a b"""
import os, sys, subprocess, shutil, unicodedata
from cal import row

LIMIT = 20 * 1024 * 1024
UP = "/mnt/user-data/uploads/T7/ETUDIET - Promotion Instagram/"
a, b = int(sys.argv[1]), int(sys.argv[2])
br = f"b{a+1:04d}r"
work = f"/tmp/{br}"
shutil.rmtree(work, ignore_errors=True)
os.makedirs(f"{work}/v")


def find(rel):
    for form in ("NFC", "NFD"):
        p = UP + unicodedata.normalize(form, rel)
        if os.path.exists(p):
            return p
    return None


done = []
for i in range(a, b):
    r = row(i)
    src = find(r["mp4"])
    if src is None:
        print("absent", r["n"])
        continue
    if os.path.getsize(src) <= LIMIT:
        continue
    out = f"{work}/v/{r['n']}.mp4"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", src, "-c:v", "libx264",
                    "-preset", "veryfast", "-crf", "23", "-pix_fmt", "yuv420p", "-c:a", "aac",
                    "-b:a", "128k", "-movflags", "+faststart", out], check=True)
    done.append((r["n"], os.path.getsize(src), os.path.getsize(out)))

if not done:
    print("rien à réencoder")
    sys.exit(0)

url = subprocess.check_output(["git", "-C", "/home/claude/etudiet-promo", "remote", "get-url", "origin"], text=True).strip()
g = lambda *c: subprocess.run(["git", "-C", work, *c], check=True, capture_output=True)
g("init", "-q"); g("remote", "add", "origin", url); g("checkout", "-q", "--orphan", br); g("add", "v")
g("-c", "user.name=etudiet", "-c", "user.email=etudiet@users.noreply.github.com", "commit", "-q", "-m", f"réencodés {br}")
g("push", "-q", "-f", "origin", br)
print(br)
for n, s0, s1 in done:
    print(n, f"{s0/1e6:.1f} Mo -> {s1/1e6:.1f} Mo")
