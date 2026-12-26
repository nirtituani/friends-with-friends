const fs=require('fs');
const load=f=>{const h=fs.readFileSync(f,'utf8');const s=h.slice(h.lastIndexOf('<script>')+8);const pre=s.slice(0,s.indexOf('const ptsFor'));
 return new Function('localStorage','document','window','location',pre+';return {CH,challengeQs,x:0}\n'+(pre.split('{').length>pre.split('}').length||true?'}'.repeat(+process.env.B||0):''))({getItem:()=>null,setItem(){}},{querySelector:()=>({}),querySelectorAll:()=>[],addEventListener(){}},{},{hash:''});};
const A=load('working-files/backup/index.before.html'),B=load('friends-with-friends-site/public/index.html');
let n=0,bad=0;for(let i=0;i<200;i++){const seed='GRP'+i+':x'+i*7;for(const c of A.CH){n++;if(JSON.stringify(A.challengeQs(seed,c))!==JSON.stringify(B.challengeQs(seed,B.CH.find(x=>x.id===c.id))))bad++;}}
console.log('old challenges compared',n,'different',bad);
let q=0,err=0;const pos=[0,0,0,0];for(let i=0;i<50;i++)for(const c of B.CH.slice(15)){const Q=B.challengeQs('S'+i,c);if(Q.length!==10)err++;for(const x of Q){q++;if(x.opts.length!==4||new Set(x.opts.map(o=>o.text)).size!==4||x.opts.filter(o=>o.right).length!==1||/Season/.test(x.title))err++,i||console.log(x.prompt,x.title);pos[x.opts.findIndex(o=>o.right)]++;}}
console.log('new ids',B.CH.slice(15).map(c=>c.id).join(),'questions',q,'errors',err,'right-answer positions',pos);
