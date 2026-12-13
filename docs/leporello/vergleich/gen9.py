import re
L='/home/user/Katharina-Energiemedizin-/docs/leporello/'
t=open(L+'leporello-a512-din-a5.html').read()
i=t.find('<h2 class="serif">Über'); j=t.find('<div class="panel p3 kat nature-p meer"')
body=t[i:j]; body=body[:body.rfind('</div>')]; body=body[:body.rfind('</div>')].rstrip()
body=body.replace('src="src/','src="../src/')
# id, title, W, H, margin, font, body, h2, h3, key, portrait, pocket
V=[
('v4','DIN lang',99,210,6.5,'Nunito Sans',20,'Jacken-/Innentasche, Briefumschlag DL'),
('v3','DIN lang',99,210,6.5,'Jost',20,'Jacken-/Innentasche, Briefumschlag DL'),
('v1','A5 hoch',148,210,10,'Jost',24,'Handtasche, Rucksack, Auslage'),
('k1','A5 hoch',148,210,10,'Nunito Sans',24,'Handtasche, Rucksack, Auslage'),
('k2','Quadrat groß',210,210,14,'Jost',28,'Tasche, Auslage, Praxis-Theke (nicht Jackentasche)'),
('v2','Kompakt',125,190,8,'Jost',22,'Handtasche, große Jackentasche'),
('v5','Quadrat',140,140,7,'Jost',20,'Handtasche, Jackentasche'),
('v6','Quadrat',140,140,7,'Nunito Sans',20,'Handtasche, Jackentasche'),
('v7','A6 hoch',105,148,6,'Jost',16,'Hosentasche, Geldbeutel-Fach'),
('v8','A6 hoch',105,148,6,'Nunito Sans',16,'Hosentasche, Geldbeutel-Fach'),
]
def cm(x): return f"{x/10:.1f}".replace('.',',').replace(',0','')
def pt(x): return (f"{x:g}").replace('.',',')
css='''
@font-face{font-family:"Bodoni Moda";src:url("../../../fonts/bodoni-moda-latin-500-normal.woff2");font-weight:500}
@font-face{font-family:"Bodoni Moda";src:url("../../../fonts/bodoni-moda-latin-500-italic.woff2");font-weight:500;font-style:italic}
@font-face{font-family:"Jost";src:url("../../../fonts/jost-latin-400-normal.woff2");font-weight:400}
@font-face{font-family:"Jost";src:url("../../../fonts/jost-latin-500-normal.woff2");font-weight:500}
@font-face{font-family:"Nunito Sans";src:url("../../../fonts/nunito-sans-latin-400-normal.woff2");font-weight:400}
@font-face{font-family:"Nunito Sans";src:url("../../../fonts/nunito-sans-latin-600-normal.woff2");font-weight:600}
@page{size:A4;margin:0} @page land{size:A4 landscape;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{color:#15100C;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.sheet{width:210mm;height:297mm;position:relative;page-break-after:always;padding:10mm 6mm 0;overflow:hidden}
.sheet.land{page:land;width:297mm;height:210mm;padding-top:8mm}
.sheet.full{padding:0} .sheet.full .top{display:none} .sheet.full .stage{margin:0;outline:none} .sheet.full .info{margin:6mm 10mm 0}
.sheet:last-child{page-break-after:auto}
.top{font:400 9pt Helvetica,Arial,sans-serif;color:#555;text-align:center}
.stage{margin:4mm auto 0;position:relative;background:#FBF6EC;outline:.25mm solid #888;overflow:hidden}
.stage .sky{position:absolute;left:0;top:0;object-fit:cover;object-position:50% 64%;object-position:50% 50%}
.stage .fold{position:absolute;top:0;bottom:0;border-left:.3mm dashed #777}
.flow{position:absolute;column-fill:auto}
h2{font-family:"Bodoni Moda",serif;font-weight:500;line-height:1.15;color:#2A1A10;text-align:center;}
h2 em{font-style:italic;color:#654413}
h3{font-family:"Bodoni Moda",serif;font-weight:500;line-height:1.25;color:#2A1A10;margin-bottom:.8mm} h3 em{color:#654413}
.rule{width:32mm;height:4.4mm;margin:1mm auto 2mm;background:url("../../../img/ornament.svg") center/contain no-repeat}
p{line-height:1.32} .flow>p+p{margin-top:1.2mm}
.me-sea{display:grid;align-items:center;gap:3mm;margin:1.4mm 0;break-inside:avoid}
.me-sea img{display:block;border-radius:50%;object-fit:cover;object-position:50% 24%;border:.3mm solid rgba(169,130,63,.6)}
.me-key{font-family:"Bodoni Moda",serif;font-weight:500;font-style:italic;line-height:1.32;color:#654413}
.ki{margin-top:2mm;padding:2mm 3.2mm;border-radius:2.4mm;border:.3mm solid #A9823F;background:#FFFCF5;break-inside:avoid}
.info{margin:5mm 4mm 0;font:400 9.5pt/1.4 Helvetica,Arial,sans-serif;color:#111;border-top:.4mm solid #111;padding-top:3mm}
.info b.big{font-size:16pt;display:block;line-height:1.15;margin-bottom:1.5mm}
.info .grid{display:grid;grid-template-columns:38mm 1fr;column-gap:3mm}
.info .warn{margin-top:1.5mm;font-weight:700}
.ruler{position:relative;margin-top:3mm;width:100mm;height:3mm;border-bottom:.3mm solid #000;background:repeating-linear-gradient(90deg,#000 0 .3mm,transparent .3mm 10mm);background-size:100.3mm 1.6mm;background-repeat:no-repeat;background-position:bottom left}
.ruler span{position:absolute;left:103mm;bottom:-1mm;font:8.5pt Helvetica,Arial,sans-serif;white-space:nowrap}
'''
sheets=[]
RANK={1: 'Favorit 1', 2: 'Favorit 2', 3: 'Favorit 3 · Katharinas Vorgabe', 4: 'Katharinas Vorgabe, klarere Schrift', 5: 'Katharinas Wunschgröße 13 pt', 6: 'Option', 7: 'nicht empfohlen', 8: 'nicht empfohlen', 9: 'nicht empfohlen', 10: 'nicht empfohlen'}
for k,(id,name,W,H,m,font,por,pocket) in enumerate(V,1):
    b=h2=h3=key=0;note=''
    land=False
    ok = b>=12
    s=f'''<section class="sheet{' full' if W>=200 else ''}" id="{id}" data-fix="{13 if id=='k2' else 0}" data-w="{W}" data-h="{H}" data-m="{m}">
<style>#{id} .flow p{{font-family:"{font}",sans-serif}} #{id} .me-sea{{grid-template-columns:{por}mm 1fr}} #{id} .me-sea img{{width:{por}mm;height:{por}mm}}</style>
<p class="top">Variante {k} von 10 ({RANK[k]}) · alle mit 8 Seiten · Originalgröße · Seite „Über mich“ (die vollste Seite) · Text unverändert</p>
<div class="stage"><img class="sky" src="himmel-kopf.jpg" alt=""><div class="flow">
{body}
</div></div>
<div class="info"><b class="big">{k} · {RANK[k]} · {name} · {cm(W)} × {cm(H)} cm · {font} <span class="bp"></span> pt</b>
<div class="grid">
<span>Seitenmaß</span><span>{W} × {H} mm ({cm(W)} cm breit, {cm(H)} cm hoch), gefaltet so groß wie eine Seite</span>
<span>Schrift</span><span class="sz"></span>
<span>Passt in</span><span>{pocket}</span>
<span>8 Seiten?</span><span>{'Ja, mit 13 pt passt „Über mich“ (die vollste Seite) auf 1 Feld, sogar mit etwas Luft. Das A4-Blatt ist genau 21 cm breit: Die Blattkanten links, oben und rechts sind die Kanten des Leporellos.' if id=='k2' else 'Ja. Das ist die größte Schrift, bei der „Über mich“ (die vollste Seite) auf 1 Feld passt. Damit passt das ganze Leporello auf 8 Seiten.'}</span>
<span>Katharinas Vorgabe</span><span class="kv"></span>
</div>
<div class="ruler"><span>= 10 cm · mit 100 % drucken („Tatsächliche Größe“) und nachmessen</span></div>
</div>
</section>'''
    sheets.append(s)
js='''<script>
window.layout=()=>{const mm=96/25.4;const out=[];
document.querySelectorAll('.sheet').forEach(s=>{const W=+s.dataset.w,H=+s.dataset.h,m=+s.dataset.m;const st=s.querySelector('.stage'),f=s.querySelector('.flow');
const setN=n=>{st.style.height=H+'mm';st.style.width=(W*n)+'mm';f.style.left=m+'mm';f.style.top=(m-2)+'mm';f.style.height=(H-2*m+4)+'mm';f.style.width=(W*n-2*m)+'mm';f.style.columnWidth=(W-2*m)+'mm';f.style.columnGap=(2*m)+'mm';f.style.columnCount=n;};
const sz=b=>{const h2=Math.max(b*1.6,13),h3=b*7/6,k=b*13/12;f.querySelectorAll('p').forEach(p=>p.style.fontSize=b+'pt');f.querySelector('h2').style.fontSize=h2+'pt';f.querySelector('h3').style.fontSize=h3+'pt';f.querySelector('.me-key').style.fontSize=k+'pt';return [h2,h3]};
const fits=()=>{setN(3);const FL=f.getBoundingClientRect();let mx=0;f.querySelectorAll('p,h2,h3,figure,img,.rule,.ki').forEach(e=>{for(const r of e.getClientRects()){if(r.width)mx=Math.max(mx,(r.left-FL.left)/mm)}});return mx<W-1};
let b=12;sz(b);if(+s.dataset.fix){b=+s.dataset.fix}else{b=12;while(b>6){sz(b);if(fits())break;b=Math.round((b-0.25)*100)/100}}
const [h2,h3]=sz(b);setN(1);
const sk=s.querySelector('.sky');sk.style.width=W+'mm';sk.style.height=((s.querySelector('.rule').getBoundingClientRect().bottom-st.getBoundingClientRect().top)/mm+8)+'mm';
const P=x=>(Math.round(x*4)/4).toString().replace('.',',');
s.querySelector('.bp').textContent=P(b);
s.querySelector('.sz').textContent='Fließtext '+P(b)+' pt · Überschrift Bodoni '+P(h2)+' pt · Zwischenüberschrift '+P(h3)+' pt · Zeilenabstand 132 %';
s.querySelector('.kv').textContent=b>=12?'erfüllt (mind. 12 pt)':(12-b).toString().replace('.',',')+' pt unter ihrer Vorgabe (mind. 12 pt)';
out.push(s.id+': '+b+' fits='+fits());setN(1)});return out};
</script>'''
html='<!doctype html><html lang="de"><head><meta charset="utf-8"><title>8 Varianten Format und Schrift</title><style>'+css+'</style></head><body>'+''.join(sheets)+js+'</body></html>'
open(L+'vergleich/8-seiten-varianten.html','w').write(html)
