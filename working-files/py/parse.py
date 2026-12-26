import re,os,json,html,sys
D=sys.argv[1]; out=[]
BAD=('scene','written','transcribed','teleplay','story','directed','note','commercial','closing','opening','end')
for f in sorted(os.listdir(D)):
    m=re.match(r'(\d+)extended\.htm',f)
    if not m: continue
    n=m.group(1); s,e=int(n[:-2]),int(n[-2:])
    raw=open(os.path.join(D,f),encoding='latin-1').read()
    raw=re.sub(r'\s*\n\s*',' ',raw)
    raw=re.sub(r'(?i)<(br|/?p|/?div|/?h[1-6])[^>]*>','\n',raw)
    txt=html.unescape(re.sub(r'<[^>]+>','',raw)); dia=[]; sd=[]
    for l in (l.strip() for l in txt.split('\n')):
        if not l: continue
        mm=re.match(r"^([A-Z][A-Za-z\.' ]{1,25}):\s*(.+)$",l)
        if mm and not mm.group(1).lower().startswith(BAD):
            t=mm.group(2); sd+=re.findall(r'[\(\[]([^\)\]]*)[\)\]]',t)
            dia.append((mm.group(1).strip().title(),re.sub(r'\s*[\(\[][^\)\]]*[\)\]]\s*',' ',t).strip()))
        elif l[0] in '[(': sd.append(l)
    out.append({'s':s,'e':e,'dia':dia,'sd':sd})
json.dump(out,open(sys.argv[2],'w')); print(len(out),'files',sum(len(x['dia']) for x in out),'lines')
