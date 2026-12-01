import sys
S={}
for f in sys.argv[1:]: exec(open(f).read())
for k,v in S.items():
    ws=[sum(len(p.split()) for p in ps) for h,ps in v]
    print(k,sum(ws),ws,'OK' if sum(ws)>=500 and min(ws)>=150 and all(len(ps)>=2 for h,ps in v) else 'FAIL')
