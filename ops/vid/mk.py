import json, sys
TW = "M210,17 L237,38 L268,56 L249,114 L252,135 L221,198 L200,281 L163,371 L132,434 L125,490 L111,485 L94,424 L53,392 L32,337 L39,274 L63,198 L88,156 L132,86 L156,52 L194,34 Z"
CSS = """*{margin:0;padding:0;box-sizing:border-box}
html,body{width:720px;height:1280px;overflow:hidden;background:#07050c}
body{font-family:'Noto Sans CJK TC','Inter',sans-serif;color:#fff;position:relative}
.bg{position:absolute;inset:0;background:radial-gradient(circle at 50% 62%,#1d1430,#07050c 70%)}
.s{position:absolute;inset:0;opacity:0;transition:none}
.h{position:absolute;left:40px;right:40px;top:110px;font-weight:900;font-size:66px;line-height:1.18;text-shadow:0 4px 18px rgba(0,0,0,.7)}
.h small{display:block;font-size:32px;font-weight:700;opacity:.8;margin-top:16px}
.y{color:#ffd21f}.r{color:#ff4d6d}.g{color:#3dff9a}.p{color:#c9a8ff}
.num{font-family:Inter,'Noto Sans CJK TC';font-weight:900}
.card{position:absolute;left:40px;right:40px;background:rgba(20,14,36,.88);border:2px solid #3a2d5c;border-radius:24px;padding:26px 30px}
.row{display:flex;justify-content:space-between;align-items:baseline;font-size:34px;font-weight:800;margin:8px 0}
.row b{font:900 58px Inter}
.bar{height:34px;border-radius:10px;margin-top:10px}
.tag{position:absolute;left:40px;bottom:70px;font:700 24px 'Noto Sans CJK TC';padding:8px 16px;border-radius:999px;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.25)}
.cta{position:absolute;left:40px;right:40px;top:760px;text-align:center;font-weight:900;font-size:58px;line-height:1.3}
.btn{display:inline-block;margin-top:30px;background:#ffd21f;color:#000;padding:18px 34px;border-radius:999px;font-size:44px}
"""
def page(cfg):
    dots = "".join(f'<g class=dot data-c="{d[2]}"><circle cx={d[0]} cy={d[1]} r=16 fill="{d[2]}"/><circle class=ring cx={d[0]} cy={d[1]} r=30 fill=none stroke="{d[2]}" stroke-width=2/><circle class=ring2 cx={d[0]} cy={d[1]} r=50 fill=none stroke="{d[2]}" stroke-width=2/></g>' for d in cfg["dots"])
    scenes = "".join(f'<div class=s data-a="{s["a"]}" data-b="{s["b"]}">{s["html"]}</div>' for s in cfg["scenes"])
    return f"""<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>
<div class=bg></div>
<svg id=map style="position:absolute;left:150px;top:{cfg.get('maptop',430)}px;opacity:{cfg.get('mapop',1)}" width=420 height=700 viewBox="0 0 300 500">
<path d="{TW}" fill="{cfg.get('fill','#1a1530')}" stroke="#b28cff" stroke-width="2"/>{dots}</svg>
{scenes}
<div class=tag>台灣住得起嗎 Home Go</div>
<script>
function ease(x){{return x<0?0:x>1?1:1-Math.pow(1-x,3)}}
window.setT=function(t){{
 document.querySelectorAll('.s').forEach(s=>{{const a=+s.dataset.a,b=+s.dataset.b;let o=0;
  if(t>=a&&t<b)o=Math.min(1,(t-a)/0.25,(b-t)/0.2);s.style.opacity=o;s.style.transform='translateY('+(1-ease((t-a)/0.4))*30+'px)';}});
 document.querySelectorAll('.ring').forEach(r=>{{const k=(t*0.8)%1;r.setAttribute('r',18+k*40);r.setAttribute('opacity',1-k)}});
 document.querySelectorAll('.ring2').forEach(r=>{{const k=(t*0.8+0.5)%1;r.setAttribute('r',18+k*40);r.setAttribute('opacity',1-k)}});
 document.querySelectorAll('[data-cnt]').forEach(e=>{{const v=+e.dataset.cnt,a=+e.dataset.at,d=e.dataset.dec|0;const x=v*ease((t-a)/0.9);
  e.textContent=x.toLocaleString('en-US',{{minimumFractionDigits:d,maximumFractionDigits:d}})+(e.dataset.suf||'')}});
 document.querySelectorAll('[data-w]').forEach(e=>{{e.style.width=(+e.dataset.w)*ease((t-(+e.dataset.at))/1.0)+'%'}});
}};setT(0);
</script></body></html>"""

def C(v, at, dec=0, suf=""):
    return f'<span class=num data-cnt="{v}" data-at="{at}" data-dec="{dec}" data-suf="{suf}">0</span>'

V = {}
# 1 Tainan (line ① 錯置比)
V["tn"] = {"dur": 15, "dots": [(58,362,"#ff4d6d"),(80,410,"#3dff9a")], "scenes": [
 {"a":0,"b":4,"html":'<div class=h>台南空屋率<br><span class=y>六都最高</span><br>還<span class=r>不夠分</span>？<small>一戶租補家庭分一間空屋</small></div>'},
 {"a":4,"b":8.5,"html":f'<div class=h style="font-size:54px">台南 <span class=r>差 {C(2811,4.3)} 戶</span></div><div class=card style="top:260px"><div class=row><span>低用電住宅</span><b class=y>{C(83353,4.4)}</b></div><div class=row><span>租補核定戶</span><b class=r>{C(86164,4.8)}</b></div><div class=row style="font-size:30px;opacity:.85"><span>空屋率 10.9%・比值</span><b style="font-size:48px">0.97</b></div></div>'},
 {"a":8.5,"b":12,"html":f'<div class=h style="font-size:54px">隔壁高雄<br><span class=g>多 {C(4771,8.8)} 間</span></div><div class=card style="top:330px"><div class=row><span>台南＋高雄</span><b class=g>+{C(1960,9.4)}</b></div><div class=row style="font-size:26px;opacity:.75"><span>帳面差額，不等於能出租的空屋</span></div></div>'},
 {"a":12,"b":15.1,"html":'<div class=h style="font-size:58px">你住的縣市<br>夠不夠分？</div><div class=cta style="top:330px"><span class=btn>點頭像，首頁有連結</span><div style="font-size:26px;font-weight:700;opacity:.7;margin-top:24px">資料：內政部、行政院（2025 下半年／114 年）</div></div>'},
]}
# 2 education (line ② 月薪÷房貸)
V["edu"] = {"dur": 15, "mapop": .35, "dots": [], "scenes": [
 {"a":0,"b":4,"html":'<div class=h>教育業年薪中位數<br><span class=y>41.5 萬</span><br>980 萬房貸<br>要繳<span class=r>幾成</span>？</div>'},
 {"a":4,"b":8.5,"html":f'<div class=h style="font-size:54px">房貸一年 <span class=y>38.9 萬</span><small>980 萬・貸 8 成・2.282%・27 年</small></div><div class=card style="top:330px"><div class=row><span>教育業</span><b class=r>{C(94,4.4,0,"%")}</b></div><div class=bar style="background:#ff4d6d" data-w="94" data-at="4.4"></div></div>'},
 {"a":8.5,"b":12,"html":f'<div class=h style="font-size:54px">金融保險業 <span class=g>114.3 萬</span></div><div class=card style="top:260px"><div class=row><span>金融保險業</span><b class=g>{C(34,8.8,0,"%")}</b></div><div class=bar style="background:#3dff9a" data-w="34" data-at="8.8"></div><div class=row style="margin-top:22px"><span>教育業</span><b class=r>94%</b></div><div class=bar style="background:#ff4d6d;width:94%"></div></div>'},
 {"a":12,"b":15.1,"html":'<div class=h style="font-size:58px">你的月薪<br>要繳幾成？</div><div class=cta style="top:330px"><span class=btn>點頭像，首頁有連結</span><div style="font-size:26px;font-weight:700;opacity:.7;margin-top:24px">資料：主計總處 114 年全年總薪資中位數；房貸為本站試算</div></div>'},
]}
# 3 hoarding tax (line ③ 政策)
V["tax"] = {"dur": 15, "mapop": .35, "dots": [], "scenes": [
 {"a":0,"b":4,"html":'<div class=h>囤房稅 2.0<br>第二年<br><span class=y>有用嗎</span>？</div>'},
 {"a":4,"b":8.5,"html":f'<div class=h style="font-size:54px">出租房屋 <span class=g>+{C(6,4.3)} 萬件</span></div><div class=card style="top:260px"><div class=row><span>114 年期</span><b>34.9 萬</b></div><div class=row><span>115 年期</span><b class=g>{C(40.9,4.5,1," 萬")}</b></div><div class=row style="font-size:30px;opacity:.85"><span>增加</span><b style="font-size:48px">+17.1%</b></div></div>'},
 {"a":8.5,"b":12,"html":f'<div class=h style="font-size:54px">非自住其他住家<br><span class=r>只少 {C(2,8.8)} 萬件</span></div><div class=card style="top:360px"><div class=row><span>114 年期</span><b>113.7 萬</b></div><div class=row><span>115 年期</span><b class=r>{C(111.7,9.0,1," 萬")}</b></div><div class=row style="font-size:30px;opacity:.85"><span>減少</span><b style="font-size:48px">−1.8%</b></div></div>'},
 {"a":12,"b":15.1,"html":'<div class=h style="font-size:58px">你那一縣<br>空屋夠分嗎？</div><div class=cta style="top:330px"><span class=btn>點頭像，首頁有連結</span><div style="font-size:26px;font-weight:700;opacity:.7;margin-top:24px">資料：財政部 115 年期房屋稅</div></div>'},
]}
for k,c in V.items():
    open(f"/home/claude/hg/{k}.html","w").write(page(c))
json.dump({k:v["dur"] for k,v in V.items()}, open("/home/claude/hg/durs.json","w"))
