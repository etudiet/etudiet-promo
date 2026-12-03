import cal,json,sys,os,unicodedata,html
TT,IG,YT="cmx7kti3f006in04kr5zgry4s","cmx7ksxgd006gn04kou8lximt","cmx7kzrvr006kn04k4p7abe76"
def f(p):
    cur='/'
    for part in p.strip('/').split('/'):
        hit=[e for e in os.listdir(cur) if unicodedata.normalize('NFC',e)==unicodedata.normalize('NFC',part)] if os.path.isdir(cur) else []
        if not hit: return None
        cur=os.path.join(cur,hit[0])
    return cur
def h(t):
    return ''.join(f"<p>{html.escape(l,quote=False)}</p>" for l in t.split('\n') if l.strip())
def build(i,media):
    r=cal.row(i); ig,title,desc=cal.parse(open(f(cal.U+r['txt']),encoding='utf-8').read())
    att=[media]
    base=dict(isPremium=False,date=r['utc'],shortLink=False,type="schedule")
    return [
     dict(base,integrationId=TT,postsAndComments=[dict(content=h(ig),attachments=att)],settings=[
        dict(key="title",value=title[:90]),dict(key="privacy_level",value="PUBLIC_TO_EVERYONE"),
        dict(key="duet",value=True),dict(key="stitch",value=True),dict(key="comment",value=True),
        dict(key="autoAddMusic",value="no"),dict(key="brand_content_toggle",value=False),
        dict(key="brand_organic_toggle",value=False),dict(key="content_posting_method",value="DIRECT_POST")]),
     dict(base,integrationId=IG,postsAndComments=[dict(content=h(ig),attachments=att)],settings=[dict(key="post_type",value="post")]),
     dict(base,integrationId=YT,postsAndComments=[dict(content=h(desc),attachments=att)],settings=[
        dict(key="title",value=title[:100]),dict(key="type",value="public"),dict(key="selfDeclaredMadeForKids",value="no")]),
    ]
if __name__=='__main__':
    m=json.load(open(sys.argv[1])); a,b=int(sys.argv[2]),int(sys.argv[3])
    out=[]
    for i in range(a,b): out+=build(i,m[cal.row(i)['n']])
    print(json.dumps(dict(socialPost=out),ensure_ascii=False))
