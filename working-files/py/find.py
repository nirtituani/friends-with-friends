import json,re,sys
P=json.load(open('parsed.json'))
for a in sys.argv[1:]:
    label,rx,n=(a.split('::')+['5'])[:3]; print('##',label); k=0
    for x in P:
        for s,t in x['dia']:
            m=re.search(rx,t,re.I)
            if m and k<int(n): k+=1; i=max(0,m.start()-90); print(f"  {x['s']}.{x['e']:02d} {s}: {t[i:m.end()+90]}")
