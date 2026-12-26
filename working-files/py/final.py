import json
def load(f): return [l.rstrip('\n').split('|',5) for l in open(f)]
F,W=load('finish.txt'),load('who.txt')
def setq(R,n,q=None,a=None,w=None,ep=None,rx=None):
    r=R[n-1]
    for i,v in ((1,q),(2,a),(3,w),(4,ep),(5,rx)):
        if v is not None: r[i]=v
f=lambda *a,**k:setq(F,*a,**k); w=lambda *a,**k:setq(W,*a,**k)
f(2,"In his detective show, Joey's robot partner has a name that spells a food: ___")
f(3,"Joey's family thinks he is ill because his face is on a poster about ___")
f(8,"Joey practises hosting a confusing game show with his friends. The show is called ___","Bamboozled","Wheel of Mayhem;Jackpot Jungle;Spin to Win","8.20","play Bamboozled")
f(9,"Phoebe's grandmother's secret cookie recipe came from a packet of ___","chocolate chips","flour;oats;butter")
f(10,"Two recipe pages stick together, so Rachel puts a layer of beef in her ___")
f(28,"Ross and Chandler's college band was called ___")
f(29,"Ross still believes his childhood dog went to live on a farm. The dog was called ___")
f(30,"Monica sorts her towels into exactly ___ categories")
f(36,"Phoebe dreams of being the girl in the TV advert for a hair remover called ___")
f(38,"To explain a missing muffin, Joey says the coffee house was invaded by a ___","raccoon","squirrel;pigeon;stray dog","9.08","a raccoon came running")
f(39,"Chandler doesn't want to be stuck at the office until midnight worrying about the ___",w="ANUS;TUSH;GENUS")
f(40,"Rachel tells Phoebe her new Pottery Barn furniture is antique. It is ___","an apothecary table","a rocking chair;a writing desk;a grandfather clock")
f(41,a="shoelaces")
f(43,"The first time Phoebe sang Smelly Cat for money, she got 25 cents and a ___")
f(44,"Rachel realised she couldn't marry Barry while looking at a wedding present: a ___")
f(47,"When the fridge breaks, Joey eats everything in it: cold cuts, ice cream and even ___")
f(48,"Ryan the Navy man had no change for Phoebe's guitar case, so he threw in ___","salt water taffy","a button;a subway token;chewing gum","2.23","salt water taffy '")
f(49,"To annoy Monica, Rachel says she bought laundry detergent without the easy-pour ___")
f(50,"Ross is so distracted while marking papers that he gives a B to a ___ catalogue","Pottery Barn","Victoria's Secret;toy shop;museum","10.05","gave a B")
w(6,"Joey mixes up two dates. Chandler reminds him that this one is the screamer",w="Andrea;Ginger;Lorraine")
w(7,"Monica learns that this person was only fun because of the drinking")
w(8,"Phoebe's boyfriend Malcom can't stop following this person")
w(9,"Rachel learns who Barry took on their honeymoon: this person")
w(10,"The whole gang adores this boyfriend of Monica's, but she isn't that keen")
w(14,"Monica learns that this boyfriend wants to be the Ultimate Fighting Champion")
w(15,"This person stole from Monica, but Monica says you forget that after ten minutes together")
w(17,"This colleague tells Phoebe to let David know they're going to Minsk")
w(18,"Rachel's friends can't believe how much this new date is like Ross")
w(19,"Phoebe thinks this person's poem says that Monica is empty")
w(20,"Ross's date with this person goes wrong because of a filthy apartment")
w(23,"Phoebe says that for a shrink, this boyfriend isn't too shrinky",rx="not too shrinky")
w(24,"Rachel admits this person is perfect for the job, but would rather hire Tag",w="Joanna;Sophie;Tilly")
w(25,"Ross can't get used to this nanny, because he's a man",w="Gavin;Russell;Kyle",rx="a guy who's a nanny")
w(26,"Chandler can't remember which Tribbiani sister he kissed. It was this one",w="Dina;Gina;Veronica")
w(27,"With Ross, this person started the I Hate Rachel Green Club")
w(28,"Frank Jr. fell in love with this teacher in Home Ec class")
w(29,"Monica's cousin comes to stay, and Chandler can't stop staring")
w(30,"Chandler doesn't respect this boss, but laughs at all the jokes anyway")
w(31,rx="three day fishing trip")
w(32,"This stranger phones for Bob. Chandler answers and says that he's Bob")
w(33,"Phoebe's dates with this person need a third guest: a translator")
w(34,"Monica cooks for this restaurant owner, who arrives stoned")
w(35,"A colleague has called Chandler by this wrong name for five years",rx="Did that guy just")
w(36,"This neighbour's will leaves everything to the noisy girls upstairs",rx="noisy girls")
w(37,"Phoebe offers this homeless woman $1,000 and a football phone")
w(38,"Phoebe's date says this ex-wife of his is crazy. Ross takes her out anyway")
w(39,"Rachel says she once kissed this college friend, and nobody believes it")
w(40,"This person took Rachel to the prom. Years later, Monica goes on a date with him")
w(42,"Pete says this trainer used to be a paid assassin, then quickly changes it to house painter")
w(43,"Frank Jr. wants to bring this friend a photo of a hooker from Times Square")
w(44,"In seventh grade, Monica wouldn't accept a necklace from this health teacher",w="Mr. Zelner;Rob Dohnen;Ned Morse")
w(45,"Phoebe confesses that she slept with this ex of Monica's right after they broke up",w="Billy Dreskin;Chip Matthews;Howard")
w(46,"Ross insults this rival of his, who has a Nobel Prize")
w(47,"This person books Phoebe to sing for children at the library")
w(48,"Phoebe calls this person her submarine guy",rx="tell us before he can|Oh ok, Ryan")
w(49,"Monica trusted this co-worker's phone number for a stripper. The woman was a hooker",w="Tim;Joey;Julio")
w(50,"When Richard is out of town, this doctor treats Monica's eye instead")
eps={}
import re
html=open('../friends-with-friends-site/public/index.html').read()
out={}
for name,R in (('FT',F),('WT',W)):
    D={str(i):[] for i in range(1,6)}
    for r in R:
        s,e=map(int,r[4].split('.')); o=r[3].split(';')
        assert len(o)==3 and r[2] not in o and '...' not in r[1] and '…' not in r[1],r
        assert name=='WT' or r[1].count('___')==1,r
        D[r[0]].append({'q':r[1],'a':r[2],'w':o,'s':s,'e':e})
    assert all(len(v)==10 for v in D.values()); out[name]=D
json.dump(out,open('new.json','w'),ensure_ascii=False)
for n,R in (('finish.final.txt',F),('who.final.txt',W)): open(n,'w').write('\n'.join('|'.join(r) for r in R)+'\n')
