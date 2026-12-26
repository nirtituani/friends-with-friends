import json
S='friends-with-friends-site/'
h=open('working-files/backup/index.before.html',encoding='utf-8').read()
N=json.load(open('working-files/new.json'))
def rep(a,b):
    global h
    assert h.count(a)==1,(h.count(a),a[:80]); h=h.replace(a,b)
j=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
rep("const SUPS = ",f"const FT = {j(N['FT'])};\nconst WT = {j(N['WT'])};\nconst SUPS = ")
rep(".lb-cat.cat-it{--c:#1d8a86}",".lb-cat.cat-it{--c:#1d8a86}.lb-cat.cat-ft{--c:#b3531a}.lb-cat.cat-wt{--c:#b0336b}")
rep(".cat-it{--c:#1d8a86;--cl:#e6f5f4}",".cat-it{--c:#1d8a86;--cl:#e6f5f4}.cat-ft{--c:#b3531a;--cl:#fbeee4}.cat-wt{--c:#b0336b;--cl:#fbeaf2}")
last="  { id: 'i5', cat: 'it', lv: 5, name: 'Prop room', desc: 'The hardest mix', opts: 4 }"
lv=[('ft','f',[('True fans','No famous catchphrases here'),('Side plots','Pies, cookies and cologne'),('Odd details','Hobbies, names and games'),('Small print','Brands, numbers and excuses'),('Rewatchers only','Blink and you missed it')]),
    ('wt','w',[('Old flames','Exes, dates and best friends'),('New arrivals','Dates and new friends'),('Familiar faces','Bosses, cousins and neighbours'),('One-episode wonders','They came, they went'),('Who was that?','Names only a rewatcher knows')])]
rows=[f"  {{ id: '{p}{i}', cat: '{c}', lv: {i}, name: '{n}', desc: '{d}', opts: 4 }}" for c,p,L in lv for i,(n,d) in enumerate(L,1)]
rep(last,last+",\n"+",\n".join(rows))
rep("it: 'Said or seen?' };","it: 'Said or seen?', ft: 'Finish the line', wt: 'Who are they talking about?' };")
rep("({ ep: 'E', q: 'Q', it: 'I' })","({ ep: 'E', q: 'Q', it: 'I', ft: 'F', wt: 'W' })")
rep("  return shuffleR(QT[String(ch.lv)]","""  if (ch.cat === 'ft' || ch.cat === 'wt') return shuffleR((ch.cat === 'ft' ? FT : WT)[String(ch.lv)], rnd).slice(0, QN).map(x => ({ kind: ch.cat, prompt: x.q, ask: ch.cat === 'ft' ? 'What goes in the blank?' : 'Who are they talking about?', opts: shuffleR([{ text: x.a, right: true }, ...x.w.map(t => ({ text: t }))], rnd), head: 'Answer: ' + x.a, title: code(x) + (epTitle(x.s, x.e) ? ' · ' + epTitle(x.s, x.e) : ''), list: [] }));
  return shuffleR(QT[String(ch.lv)]""")
rep("'Was it mentioned, shown, both or neither?', 'I']]","'Was it mentioned, shown, both or neither?', 'I'], ['ft', 'Finish the line', 'One word is missing. Do you remember the scene?', 'F'], ['wt', 'Who are they talking about?', 'Read the clue and name the person.', 'W']]")
rep("n + l.length, 0)} items, written","n + l.length, 0)} items, ${[FT, WT].reduce((n, o) => n + Object.values(o).reduce((m, l) => m + l.length, 0), 0)} scene clues, written")
open(S+'public/index.html','w',encoding='utf-8').write(h)
r=open('working-files/backup/firestore.before.rules').read()
a="'i1', 'i2', 'i3', 'i4', 'i5']"; assert r.count(a)==1
open(S+'firestore.rules','w').write(r.replace(a,a[:-1]+", 'f1', 'f2', 'f3', 'f4', 'f5', 'w1', 'w2', 'w3', 'w4', 'w5']"))
