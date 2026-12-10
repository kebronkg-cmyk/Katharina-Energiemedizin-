import re
L='/home/user/Katharina-Energiemedizin-/docs/leporello/'
t=open(L+'leporello-a512-din-a5.html').read()
i=t.find('<h2 class="serif">Über'); j=t.find('<div class="panel p3 kat nature-p meer"')
body=t[i:j]; body=body[:body.rfind('</div>')]; body=body[:body.rfind('</div>')].rstrip()
body=body.replace('src="src/','src="../src/')
# id, title, W, H, margin, font, body, h2, h3, key, portrait, pocket
V=[
('v1','A5 hoch',148,210,10,'Jost',12,20,14,13,24,'Handtasche, Rucksack, Auslage','aktuelle Fassung, erfüllt Katharinas Vorgabe (mind. 12 pt)'),
('v2','A5 hoch',148,210,10,'Jost',11,19,13,12,24,'Handtasche, Rucksack, Auslage','1 pt kleiner als Katharinas Vorgabe'),
('v3','DIN lang',99,210,7,'Jost',12,18,14,13,20,'Jacken-/Innentasche, Briefumschlag DL','erfüllt Katharinas Vorgabe (mind. 12 pt)'),
('v4','DIN lang',99,210,7,'Jost',11,17,13,12,20,'Jacken-/Innentasche, Briefumschlag DL','1 pt kleiner als Katharinas Vorgabe'),
('v5','DIN lang',99,210,7,'Nunito Sans',10.5,17,12.5,11.5,20,'Jacken-/Innentasche, Briefumschlag DL','andere Schrift: Nunito Sans hat größere Kleinbuchstaben und wirkt bei 10,5 pt etwa so groß wie Jost 11,5 pt, ist aber offiziell kleiner als 12 pt'),
('v6','Quadrat',125,125,8,'Jost',11,17,13,12,20,'Jackentasche, kleine Handtasche','1 pt kleiner als Katharinas Vorgabe'),
('v7','A6 hoch',105,148,7,'Jost',11,16,12.5,11.5,18,'Hosentasche, Geldbeutel-Fach','1 pt kleiner als Katharinas Vorgabe'),
('v8','A6 hoch',105,148,6.5,'Nunito Sans',10,15,12,11,18,'Hosentasche, Geldbeutel-Fach','andere Schrift, 10 pt: deutlich kleiner als Katharinas Vorgabe'),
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
.sheet:last-child{page-break-after:auto}
.top{font:400 9pt Helvetica,Arial,sans-serif;color:#555;text-align:center}
.stage{margin:4mm auto 0;position:relative;background:#FBF6EC;outline:.25mm solid #888;overflow:hidden}
.stage .sky{position:absolute;left:0;top:0;object-fit:cover;object-position:50% 64%;opacity:.55;-webkit-mask-image:linear-gradient(#000 35%,transparent 100%);mask-image:linear-gradient(#000 35%,transparent 100%)}
.stage .fold{position:absolute;top:0;bottom:0;border-left:.3mm dashed #777}
.flow{position:absolute;column-fill:auto}
h2{font-family:"Bodoni Moda",serif;font-weight:500;line-height:1.15;color:#2A1A10;text-align:center;position:relative;text-shadow:0 0 1.5mm #FFFAF0,0 0 3mm #FFFAF0,0 0 6mm #FFFAF0}
h2::before{content:'';position:absolute;z-index:-1;left:15%;right:15%;top:-30%;bottom:-30%;background:radial-gradient(ellipse at center,rgba(255,250,240,.95) 0,rgba(255,250,240,.7) 45%,rgba(255,250,240,0) 72%)}
.flow{z-index:1}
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
for k,(id,name,W,H,m,font,b,h2,h3,key,por,pocket,note) in enumerate(V,1):
    land=False
    ok = b>=12
    s=f'''<section class="sheet{' land' if land else ''}" id="{id}" data-w="{W}" data-h="{H}" data-m="{m}">
<style>#{id} .flow p{{font-family:"{font}",sans-serif;font-size:{b}pt}} #{id} h2{{font-size:{h2}pt}} #{id} h3{{font-size:{h3}pt}} #{id} .me-key{{font-size:{key}pt}} #{id} .me-sea{{grid-template-columns:{por}mm 1fr}} #{id} .me-sea img{{width:{por}mm;height:{por}mm}}</style>
<p class="top">Variante {k} von 8 · Originalgröße · Seite „Über mich“ (die Seite mit dem meisten Text) · Text unverändert</p>
<div class="stage"><img class="sky" src="../../flyer/src/hoch-osten.jpg" alt=""><div class="flow">
{body}
</div></div>
<div class="info"><b class="big">{k} · {name} · {cm(W)} × {cm(H)} cm · {font} {pt(b)} pt</b>
<div class="grid">
<span>Seitenmaß</span><span>{W} × {H} mm ({cm(W)} cm breit, {cm(H)} cm hoch), gefaltet so groß wie eine Seite</span>
<span>Schrift</span><span>Fließtext {font} {pt(b)} pt · Überschrift Bodoni {pt(h2)} pt · Zwischenüberschrift {pt(h3)} pt · Zeilenabstand 132 %</span>
<span>Passt in</span><span>{pocket}</span>
<span>Platz</span><span class="need"></span>
<span>Hinweis</span><span>{note}</span>
</div>
<div class="ruler"><span>= 10 cm · mit 100 % drucken („Tatsächliche Größe“) und nachmessen</span></div>
</div>
</section>'''
    sheets.append(s)
js='''<script>
window.layout=()=>{const mm=96/25.4;const out=[];let f1=null;
document.querySelectorAll('.sheet').forEach(s=>{const W=+s.dataset.w,H=+s.dataset.h,m=+s.dataset.m;const st=s.querySelector('.stage'),f=s.querySelector('.flow');
const setN=n=>{st.style.height=H+'mm';st.style.width=(W*n)+'mm';f.style.left=m+'mm';f.style.top=(m-2)+'mm';f.style.height=(H-2*m+4)+'mm';f.style.width=(W*n-2*m)+'mm';f.style.columnWidth=(W-2*m)+'mm';f.style.columnGap=(2*m)+'mm';f.style.columnCount=n;};
setN(4);const FL=f.getBoundingClientRect();let cols={};
f.querySelectorAll('p,h2,h3,figure,img,.rule').forEach(e=>{for(const r of e.getClientRects()){if(!r.width)continue;const c=Math.floor(((r.left-FL.left)/mm+1)/W);cols[c]=Math.max(cols[c]||0,(r.bottom-FL.top)/mm)}});
const n=Math.max(...Object.keys(cols).map(Number))+1;const fill=(n-1)+cols[n-1]/(H-2*m+4);if(f1===null)f1=fill;
setN(n);if(W*n>198)s.classList.add('land');const sk=s.querySelector('.sky');sk.style.width=W+'mm';sk.style.height=((s.querySelector('.rule').getBoundingClientRect().bottom-st.getBoundingClientRect().top)/mm+8)+'mm';
for(let i=1;i<n;i++){const d=document.createElement('div');d.className='fold';d.style.left=(W*i)+'mm';st.appendChild(d)}
let est=Math.max(8,Math.ceil(8*fill/f1/2-0.05)*2);
s.querySelector('.need').textContent=(n==1?'Diese Seite passt auf 1 Feld.':'Diese Seite braucht '+n+' Felder (gestrichelte Linie = Falz).')+' Das ganze Leporello hätte ca. '+est+' Seiten'+(est==8?' (wie jetzt).':' statt 8.');
out.push(s.id+': n='+n+' fill='+fill.toFixed(2)+' est='+est)});return out};
</script>'''
html='<!doctype html><html lang="de"><head><meta charset="utf-8"><title>8 Varianten Format und Schrift</title><style>'+css+'</style></head><body>'+''.join(sheets)+js+'</body></html>'
open(L+'vergleich/8-varianten-ueber-mich.html','w').write(html)
