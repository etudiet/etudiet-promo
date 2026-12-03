import json,sys,posts,cal
m=json.load(open('/home/claude/tools/media_all.json'))
a,b=int(sys.argv[1]),int(sys.argv[2])
for i in range(a,b):
    p=posts.build(i,m[cal.row(i)['n']])
    print(f"## {i} {p[0]['date']} {m[cal.row(i)['n']]}")
    print("T:",p[0]['settings'][0]['value'])
    print("IG:",p[0]['postsAndComments'][0]['content'])
    print("YT:",p[2]['postsAndComments'][0]['content'])
