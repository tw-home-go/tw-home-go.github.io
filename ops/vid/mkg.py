import json
B="/home/claude/hg"
CSS="""*{margin:0;padding:0;box-sizing:border-box}
html,body{width:720px;height:1280px;overflow:hidden;background:#07050c}
body{font-family:'Noto Sans CJK TC','Inter',sans-serif;color:#fff;position:relative}
.ph{position:absolute;inset:0;background-size:cover;background-position:center}
.s{position:absolute;inset:0;opacity:0}
.top{position:absolute;left:0;right:0;top:60px;padding:28px 40px;background:#000c;font-weight:900;font-size:60px;line-height:1.18}
.top small{display:block;font-size:30px;font-weight:700;opacity:.85;margin-top:12px}
.y{color:#ffd21f}.r{color:#ff4d8d}.g{color:#3dff9a}
.num{font-family:Inter,'Noto Sans CJK TC';font-weight:900}
.L{position:absolute;left:24px;width:320px;text-align:center}.R{position:absolute;left:376px;width:320px;text-align:center}
.lab{font:800 38px 'Noto Sans CJK TC';background:#000a;display:inline-block;padding:6px 16px;border-radius:12px}
.big{font:900 104px Inter;line-height:1;text-shadow:0 6px 24px #000}
.unit{font:800 34px 'Noto Sans CJK TC';text-shadow:0 4px 14px #000}
.card{position:absolute;left:40px;right:40px;background:rgba(14,10,26,.9);border:2px solid #3a2d5c;border-radius:24px;padding:26px 30px}
.ar{display:flex;align-items:center;gap:14px;margin:12px 0;font:800 28px 'Noto Sans CJK TC'}
.ar span{width:130px;flex:none}.ar i{display:block;height:40px;border-radius:8px;background:#6d5aa8}.ar b{font:900 32px Inter;width:110px;text-align:right;flex:none}
.tag{position:absolute;left:40px;bottom:70px;font:700 24px 'Noto Sans CJK TC';padding:8px 16px;border-radius:999px;background:rgba(0,0,0,.5);border:1px solid rgba(255,255,255,.25)}
.btn{display:inline-block;margin-top:30px;background:#ffd21f;color:#000;padding:18px 34px;border-radius:999px;font-size:44px;font-weight:900}
"""
def C(v,at,dec=0,suf=""): return f'<span class=num data-cnt="{v}" data-at="{at}" data-dec="{dec}" data-suf="{suf}">0</span>'
ages=[("未滿25歲",45.8),("25–29歲",55.3),("30–39歲",62.5),("40–49歲",66),("50–64歲",61.6),("65歲以上",46.3)]
bars="".join(f'<div class=ar><span>{a}</span><div style="flex:1"><i data-w="{v/66*100:.1f}" data-at="{4.4+k*0.15}" style="{"background:#ff4d8d" if a=="25–29歲" else "background:#3dff9a;box-shadow:0 0 18px #3dff9a" if a=="40–49歲" else ""}"></i></div><b>{v}</b></div>' for k,(a,v) in enumerate(ages))
scenes=[
 (0,4.2,f'''<div class=top>工作 20 年<br>年薪中位數<br>只多 <span class=y style="white-space:nowrap">10.7 萬</span>？</div>
 <div class=L style="top:600px"><div class=lab>25–29 歲</div><div class=big style="margin-top:20px">55.3</div><div class=unit>萬／年</div></div>
 <div class=R style="top:600px"><div class=lab>40–49 歲</div><div class="big g" style="margin-top:20px">66</div><div class=unit>萬／年</div></div>'''),
 (4.2,8.6,f'''<div class=top style="font-size:52px">40–49 歲是<span class=g>最高點</span><small>50 歲以後往下掉</small></div>
 <div class=card style="top:400px">{bars}<div style="font:700 22px 'Noto Sans CJK TC';opacity:.7;margin-top:14px">全年總薪資中位數（萬元）・不同年齡層，不是同一個人</div></div>'''),
 (8.6,12.2,f'''<div class=top style="font-size:50px">980 萬房貸<br>一年 <span class=y>38.9 萬</span>要繳幾成？</div>
 <div class=L style="top:620px"><div class=lab>25–29 歲</div><div class="big r" style="margin-top:20px">{C(70,8.9,0,"%")}</div><div class=unit>的年薪</div></div>
 <div class=R style="top:620px"><div class=lab>40–49 歲</div><div class="big g" style="margin-top:20px">{C(59,9.2,0,"%")}</div><div class=unit>的年薪</div></div>'''),
 (12.2,15.1,'''<div class=top style="font-size:56px">你幾歲？<br>年薪排第幾？</div>
 <div style="position:absolute;left:40px;right:40px;top:640px;text-align:center"><span class=btn>點頭像，首頁有連結</span>
 <div style="font:700 24px 'Noto Sans CJK TC';margin-top:26px;background:#000a;padding:10px;border-radius:10px">資料：主計總處 114 年全年總薪資中位數（年齡別）<br>房貸：貸 8 成、2.282%、27 年，本站試算</div></div>'''),
]
sc="".join(f'<div class=s data-a="{a}" data-b="{b}">{h}</div>' for a,b,h in scenes)
html=f"""<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>
<div class=ph id=p1 style="background-image:url(file://{B}/img/home_windows.jpg);clip-path:inset(0 50% 0 0);filter:brightness(.6)"></div>
<div class=ph id=p2 style="background-image:url(file://{B}/img/home_empty.jpg);clip-path:inset(0 0 0 50%);filter:brightness(.55)"></div>
<div id=dim style="position:absolute;inset:0;background:#07050c;opacity:0"></div>
<div style="position:absolute;left:356px;top:0;bottom:0;width:8px;background:#ffd21f;box-shadow:0 0 30px #ffd21f" id=line></div>
{sc}<div class=tag>台灣住得起嗎 Home Go</div>
<script>
function ease(x){{return x<0?0:x>1?1:1-Math.pow(1-x,3)}}
window.setT=function(t){{
 document.querySelectorAll('.s').forEach(s=>{{const a=+s.dataset.a,b=+s.dataset.b;let o=0;if(t>=a&&t<b)o=Math.min(1,(t-a)/0.2,(b-t)/0.2);if(a==0&&t<b)o=Math.min(1,(b-t)/0.2);s.style.opacity=o;s.style.transform='translateY('+(1-ease((t-a)/0.4))*(a==0?0:30)+'px)'}});
 const mid=(t>=4.2&&t<8.6);document.getElementById('dim').style.opacity=mid?0.75:0;document.getElementById('line').style.opacity=mid?0:1;
 const z=1+0.04*t/15;['p1','p2'].forEach(i=>document.getElementById(i).style.transform='scale('+z+')');
 document.querySelectorAll('[data-cnt]').forEach(e=>{{const v=+e.dataset.cnt,a=+e.dataset.at,d=e.dataset.dec|0;e.textContent=(v*ease((t-a)/0.8)).toLocaleString('en-US',{{minimumFractionDigits:d,maximumFractionDigits:d}})+(e.dataset.suf||'')}});
 document.querySelectorAll('[data-w]').forEach(e=>{{e.style.width=(+e.dataset.w)*ease((t-(+e.dataset.at))/0.8)+'%'}});
}};setT(0);
</script></body></html>"""
open(f"{B}/age.html","w").write(html)
