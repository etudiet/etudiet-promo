import cal,json,sys
from posts import f
a,b,kind=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
out=[]
for i in range(a,b):
    R=cal.row(i)
    if not f(cal.U+R[kind]): out.append(cal.B+R[kind])
print(len(out))
for p in out: print(json.dumps(p,ensure_ascii=False))
