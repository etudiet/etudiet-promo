# usage: branch_push.py a b  -> push videos rows [a,b) to orphan branch bAAAA, print raw base
import cal,os,sys,shutil,subprocess
from posts import f
a,b=int(sys.argv[1]),int(sys.argv[2])
br=f"b{a+1:04d}"
W=f"/home/claude/work_{br}"
R="/home/claude/etudiet-promo"
if os.path.exists(W): shutil.rmtree(W)
os.makedirs(W+"/v")
done=[]
for i in range(a,b):
    r=cal.row(i); src=f(cal.U+r['mp4'])
    if src: shutil.copy(src,f"{W}/v/{r['n']}.mp4"); done.append(r['n'])
def g(*c,cwd=W): return subprocess.run(["git",*c],cwd=cwd,capture_output=True,text=True)
g("init","-q","-b",br)
g("add","v")
g("-c","user.name=etudiet","-c","user.email=etudiet@users.noreply.github.com","commit","-qm",f"Videos {done[0]}-{done[-1]}\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_016BWsgtSyzd9rjCWqcgzb7x")
g("remote","add","origin","https://github.com/etudiet/etudiet-promo")
p=g("push","-q","-f","origin",br)
print("branch",br,"videos",done,"push rc",p.returncode,p.stderr[-300:])
