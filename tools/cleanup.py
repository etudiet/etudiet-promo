# Après programmation d'un lot [a,b) : supprime les copies mp4 stagées, le dossier /tmp du lot réencodé, et les objets git inutiles.
import os, sys, shutil, unicodedata, subprocess
from cal import row
a,b=int(sys.argv[1]),int(sys.argv[2])
B='/mnt/user-data/uploads/T7/ETUDIET - Promotion Instagram/'
n=0
for i in range(a,b):
    p=B+row(i)['mp4']
    for c in (p, unicodedata.normalize('NFC',p), unicodedata.normalize('NFD',p)):
        if os.path.isfile(c): os.remove(c); n+=1; break
for d in (f"/tmp/b{a+1:04d}", f"/tmp/b{a+1:04d}r"):
    shutil.rmtree(d, ignore_errors=True)
r='/home/claude/etudiet-promo'
subprocess.run(['git','-C',r,'reflog','expire','--expire=now','--all'])
subprocess.run(['git','-C',r,'gc','-q','--prune=now'])
print("supprimés:",n)
