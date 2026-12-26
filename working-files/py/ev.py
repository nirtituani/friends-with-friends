import json,re,sys
P=json.load(open('parsed.json'))
for l in sys.stdin:
    l=l.rstrip('\n')
    if not l: continue
    k,rx=l.split('::'); hits=[]
    for x in P:
        for s,t in x['dia']+[('*',z) for z in x['sd']]:
            m=re.search(rx,t,re.I)
            if m: hits.append((x['s'],x['e'],s,t[max(0,m.start()-70):m.end()+80]))
    print(f"[{k}] {len(hits)}"); [print(f"   {a}.{b:02d} {s}: {t}") for a,b,s,t in hits[:3]]
