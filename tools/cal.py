import csv,datetime,json,sys,os,re
B="/Volumes/T7/ETUDIET - Promotion Instagram/"
U="/mnt/user-data/uploads/T7/ETUDIET - Promotion Instagram/"
r=list(csv.DictReader(open(U+"Calendrier de l'année.csv",encoding='utf-8-sig'),delimiter=';'))
START=datetime.date(2026,12,4)
HM={'7 h 30':(7,30),'12 h 15':(12,15),'19 h':(19,0)}
def row(i):
    x=r[i]; s,v=x['Série (dossier)'],x['Vidéo']
    rel = s+'/' if s==v else s+'/'+v+'/'
    mp4 = ('00 - ETUDIET - video generale' if v.startswith('00 -') else v)+'.mp4'
    d=START+datetime.timedelta(days=i//3); h,m=HM[x['Heure']]
    loc=datetime.datetime(d.year,d.month,d.day,h,m)
    # Paris offset: CET +1 until 2027-03-28 02:00, CEST +2 until 2027-10-31, then +1
    off=2 if datetime.datetime(2027,3,28,2)<=loc<datetime.datetime(2027,10,31,3) else 1
    utc=loc-datetime.timedelta(hours=off)
    return dict(i=i,n=f"{i+1:04d}",video=v,rel=rel,mp4=rel+mp4,txt=rel+'texte du post.md',utc=utc.strftime('%Y-%m-%dT%H:%M:%S.000Z'),local=loc.strftime('%a %d/%m %H:%M'))
def parse(t):
    t=t.replace('\r','')
    ig=re.search(r'## Instagram et TikTok\n(.*?)\n## ',t,re.S).group(1).strip()
    yt=t.split('## YouTube Shorts',1)[1]
    title=re.search(r'Titre\s*:\s*(.+)',yt).group(1).strip()
    desc=yt.split('Description :',1)[1].strip() if 'Description :' in yt else ''
    return ig,title,desc
if __name__=='__main__':
    a,b=int(sys.argv[2]),int(sys.argv[3])
    if sys.argv[1]=='paths':
        p=[]
        for i in range(a,b):
            R=row(i)
            if not os.path.exists(U+R['mp4']): p.append(B+R['mp4'])
            if not os.path.exists(U+R['txt']): p.append(B+R['txt'])
        print(json.dumps(p,ensure_ascii=False))
