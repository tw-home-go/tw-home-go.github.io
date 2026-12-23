import json
V={}
V['tn']=dict(
 hook='台南空屋率<span class=y>六都最高</span><br>還是<span class=r>不夠分</span>？<small>10.9% 的房子幾乎不用電</small>',
 pts=[[51,337,'#ff4d8d'],[63,371,'#3dff9a']],
 bars=[dict(l='台南 低用電住宅（間）',v=83353,c='#ffd21f'),dict(l='台南 領租金補貼（戶）',v=86164,c='#ff4d6d'),dict(l='高雄 低用電住宅（間）',v=119437,c='#3dff9a')],
 big=dict(k='−2,811',u='戶分不到',c='#ff4d6d',s='一戶分一間：86,164 − 83,353<br>隔壁高雄卻<span class=g>多 4,771 間</span>'),
 st=['空屋率最高','#ff4d6d'],st2=['只差 3%','#ffd21f','#000'],
 ask='你住的縣市夠分嗎？<br>留言告訴我們 ▼',
 cap=[[0,'台南 <span class=y>10.9%</span>'],[1.1,'六都最高'],[2.2,'夠分嗎？'],[3.3,'空屋 <span class=y>83,353</span>'],[4.5,'租補 <span class=r>86,164</span> 戶'],[5.8,'高雄 <span class=g>119,437</span>'],[7.0,'減一下'],[7.8,'差 <span class=r>2,811</span> 戶'],[9.0,'高雄<span class=g>多 4,771</span>'],[10.2,'比率高≠夠住'],[11.4,'']],
 src='資料：內政部 2025 下半年低度使用（用電）住宅、行政院 114 年租金補貼核定戶數；減法為本站試算')
V['edu']=dict(
 hook='教育業年薪中位數<br><span class=y>41.5 萬</span><br>繳房貸要<span class=r>幾成</span>？<small>同一間 980 萬的房子</small>',
 pts=[],glow=True,
 bars=[dict(l='教育業 年薪中位數',v=93.8,dp=0,u='%',c='#ff4d6d'),dict(l='全國 年薪中位數 60.2 萬',v=64.7,dp=0,u='%',c='#ffd21f'),dict(l='金融保險業 114.3 萬',v=34.1,dp=0,u='%',c='#3dff9a')],
 big=dict(k='94%',u='年薪拿去繳房貸',c='#ff4d6d',s='房貸一年約 38.9 萬<br>金融保險業只要 <span class=g>34%</span>'),
 st=['教育業','#2f6bff'],st2=['差 2.8 倍','#ffd21f','#000'],
 ask='你的行業要繳幾成？<br>留言你的行業 ▼',
 cap=[[0,'教育業 <span class=y>41.5 萬</span>'],[1.1,'買 980 萬'],[2.2,'要繳幾成？'],[3.3,'教育業 <span class=r>94%</span>'],[4.5,'全國 <span class=y>65%</span>'],[5.6,'金融 <span class=g>34%</span>'],[6.8,'同一間房子'],[7.8,'<span class=r>94%</span> 的年薪'],[9.0,'只剩 2.6 萬'],[10.2,'怎麼過一年？'],[11.4,'']],
 src='資料：主計總處 114 年受僱員工全年總薪資中位數（行業別）；980 萬、貸 8 成、2.282%、324 期為本站試算')
V['tax']=dict(
 hook='囤房稅 2.0<br><span class=y>有用嗎？</span><small>財政部 115 年期房屋稅數字</small>',
 pts=[],glow=True,
 bars=[dict(l='出租房屋 去年（萬件）',v=34.9,dp=1,c='#4fe3ff'),dict(l='出租房屋 今年（萬件）',v=40.9,dp=1,c='#3dff9a'),dict(l='空（閒）置加重課稅（萬件）',v=111.7,dp=1,c='#ff4d6d')],
 big=dict(k='+6萬',u='件出租房屋',c='#3dff9a',s='年增 17.1%<br>空（閒）置只少 <span class=r>2 萬件（−1.8%）</span>'),
 st=['第 2 年','#ff4d6d'],st2=['還有 111.7 萬','#ffd21f','#000'],
 ask='囤房稅該再加重嗎？<br>留言你的看法 ▼',
 cap=[[0,'囤房稅 <span class=y>2.0</span>'],[1.1,'第 2 年了'],[2.2,'有用嗎？'],[3.3,'出租 <span class=c>34.9 萬</span>'],[4.5,'變 <span class=g>40.9 萬</span>'],[5.8,'閒置 <span class=r>111.7 萬</span>'],[7.0,'看變化'],[7.8,'出租 <span class=g>+6 萬</span>'],[9.0,'閒置 <span class=r>−2 萬</span>'],[10.2,'還有 111.7 萬'],[11.4,'']],
 src='資料：財政部 115-07-08 新聞稿（115 年期房屋稅開徵情形）；件數為房屋稅開徵件數')
for k,v in V.items(): open(k+'.json','w').write(json.dumps(v,ensure_ascii=False))
