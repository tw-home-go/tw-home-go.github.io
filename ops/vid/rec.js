const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const k=process.argv[2],dur=+process.argv[3],fps=30;
const b=await chromium.launch();const p=await b.newPage({viewport:{width:720,height:1280},deviceScaleFactor:1.5});
await p.goto('file:///home/claude/hg/'+k+'.html');await p.waitForTimeout(500);
fs.mkdirSync('/home/claude/hg/f_'+k,{recursive:true});
for(let i=0;i<dur*fps;i++){await p.evaluate(t=>setT(t),i/fps);await p.screenshot({path:`/home/claude/hg/f_${k}/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:90});}
await b.close();})();
