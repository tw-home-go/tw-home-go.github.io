const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [k,dur]=[process.argv[2],+process.argv[3]];const cfg=fs.readFileSync(k+'.json','utf8');
fs.mkdirSync('f_'+k,{recursive:true});const b=await chromium.launch();const p=await b.newPage({viewport:{width:720,height:1280}});
await p.goto('file:///home/claude/vid/t.html#'+encodeURIComponent(cfg));await p.waitForTimeout(500);
const n=Math.round(dur*30);for(let i=0;i<n;i++){await p.evaluate(t=>setT(t),i/30);await p.screenshot({path:`f_${k}/${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:88});}
await b.close();})();
