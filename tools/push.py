import cal,os,sys,unicodedata,shutil,subprocess,json
def f(p):
    for q in (p,unicodedata.normalize('NFD',p),unicodedata.normalize('NFC',p)):
        if os.path.exists(q): return q
a,b=int(sys.argv[1]),int(sys.argv[2])
R=os.path.expanduser('/home/claude/etudiet-promo')
miss=[]
for i in range(a,b):
    r=cal.row(i); src=f(cal.U+r['mp4']); dst=f"{R}/v/{r['n']}.mp4"
    if not src: miss.append(i); continue
    if not os.path.exists(dst): shutil.copy(src,dst)
print('missing',miss)
