// Usage: node choc-ngram.mjs <slug> [N=8]  — lists N-word runs a Promise/Teddy/Chocolate post shares with any other Promise, Teddy or Chocolate post.
// URLs and full template names are excluded (they are required verbatim).
import fs from 'fs';
const R='/Users/admin/Desktop/Suyash/gifts/blog-automation/content/batches/';
const want=process.argv[2]; const N=+(process.argv[3]||8);
const docs=[];
for(const d of fs.readdirSync(R).filter(d=>/(wedd|marri|shaadi|shadi|invit|nikah|ganesh|navratri|garba|dandiya|-india-)/.test(d))){const bd=R+d+'/blogs';if(!fs.existsSync(bd))continue;
 for(const f of fs.readdirSync(bd)){if(!f.endsWith('.json'))continue;let j;try{j=JSON.parse(fs.readFileSync(bd+'/'+f,'utf8'))}catch(e){continue}
  let t=j.article.contentMarkdown+' '+(j.article.faqs||[]).map(q=>q.answer).join(' ')+' '+(j.article.excerpt||'')+' '+(j.article.metaDescription||'');
  t=t.replace(/https?:\/\/\S+/g,' ').replace(/[A-Z][^\]\)\n]{0,40} ✦ [^\]\)\n]+/g,' ').replace(/(Rose|Propose|Chocolate|Teddy|Promise|Hug|Kiss|Valentine.s) Day ✦ (Premium|Ultra) — [^\]\)]+/g,' ');
  docs.push({id:d.replace(/2026-12-(0[89]|1[01])-/,'')+'/'+f.replace('.json',''),slug:f.replace('.json',''),t:t.toLowerCase().replace(/[^\p{L}\p{N}\s]/gu,' ').split(/\s+/).filter(Boolean)});}}
const me=docs.find(d=>d.slug===want); if(!me){console.log('slug not found');process.exit(1);}
const grams=new Map();for(let k=0;k+N<=me.t.length;k++)grams.set(me.t.slice(k,k+N).join(' '),k);
const hits=new Map();
for(const d of docs){if(d===me)continue;for(let k=0;k+N<=d.t.length;k++){const g=d.t.slice(k,k+N).join(' ');if(grams.has(g)){if(!hits.has(g))hits.set(g,new Set());hits.get(g).add(d.id);}}}
console.log(`${want}: ${hits.size} shared ${N}-grams`);
for(const[g,s]of[...hits].sort((a,b)=>grams.get(a[0])-grams.get(b[0])))console.log('  "'+g+'"  <- '+[...s].slice(0,3).join(', '));
