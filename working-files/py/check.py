import json,re,sys
P={(x['s'],x['e']):x for x in json.load(open('parsed.json'))}
for f in sys.argv[1:]:
    for n,l in enumerate(open(f),1):
        lv,q,a,w,ep,rx=l.rstrip('\n').split('|',5); s,e=map(int,ep.split('.'))
        x=P.get((s,e)) or P.get((s,e-1)); L=x['dia']+[['*',z] for z in x['sd']]
        i=next((i for i,(p,t) in enumerate(L) if re.search(rx,t,re.I)),None)
        print(f'[{f[0]}{n}] {ep} {a} <- {q[-60:]}'); 
        if i is None: print('   !!! NO MATCH'); continue
        for p,t in L[max(0,i-1):i+2]:
            m=re.search(rx,t,re.I); j=max(0,m.start()-130) if m else 0; print('   ',p+':',t[j:j+260])
