"""Writes index.html. Edit the texts and lists here, then run:  python tools/page.py"""
import urllib.parse
from scene import scene
from dash import cluster, screen
face=open('tools/logo-face.txt').read()
LIVE='https://artkelmendi.github.io/coding-elektro-lenti/'
WA='https://wa.me/38343755227?text='
wa=lambda t: WA+urllib.parse.quote(t)
def img(n,alt,sizes,w=1000,h=1000,full=1638,cls='',lazy=True):
    return (f'<img{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} src="img/{n}-m.webp" srcset="img/{n}-s.webp 480w, img/{n}-m.webp 960w, img/{n}.webp {full}w" '
            f'sizes="{sizes}" width="{w}" height="{h}" alt="{alt}"{" loading=lazy" if lazy else ""} decoding="async">')
IC={'wa':'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2.2a9.7 9.7 0 0 0-8.3 14.7L2.3 21.7l5-1.3A9.7 9.7 0 1 0 12 2.200Zm0 17.700a8 8 0 0 1-4.100-1.100l-.3-.2-2.900.8.8-2.900-.2-.3A8 8 0 1 1 12 19.900Zm4.400-6c-.2-.1-1.400-.7-1.600-.8-.2-.1-.4-.1-.5.1l-.8.9c-.1.200-.3.200-.500.100a6.500 6.500 0 0 1-3.200-2.800c-.2-.4.2-.4.700-1.300.1-.200 0-.3 0-.4l-.8-1.800c-.2-.5-.4-.4-.5-.4h-.5a.9.9 0 0 0-.7.3 2.800 2.800 0 0 0-.9 2.100c0 1.200.9 2.400 1 2.600.1.200 1.800 2.700 4.300 3.800 1.600.7 2.200.7 3 .6.5-.1 1.400-.6 1.600-1.200.2-.5.2-1 .1-1.100l-.7-.4Z"/></svg>',
'tel':'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.800" stroke-linejoin="round" d="M5.200 3.500h3.300l1.600 4.200-2 1.500a12 12 0 0 0 5.700 5.700l1.500-2 4.200 1.600v3.300a1.800 1.800 0 0 1-2 1.800A15.800 15.800 0 0 1 3.400 5.500a1.800 1.800 0 0 1 1.800-2Z"/></svg>',
'ig':'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.800"><rect x="3.500" y="3.500" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/></g><circle cx="16.900" cy="7.100" r="1.100" fill="currentColor"/></svg>',
'fb':'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M13.700 21v-7.600h2.600l.4-3h-3V8.500c0-.9.300-1.500 1.500-1.500h1.600V4.300A21 21 0 0 0 14.500 4c-2.300 0-3.900 1.400-3.900 4v2.400H8v3h2.600V21h3.100Z"/></svg>',
'pin':'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.800"><path d="M12 21s6.800-6 6.800-11.200a6.800 6.800 0 0 0-13.600 0C5.200 15 12 21 12 21Z"/><circle cx="12" cy="9.800" r="2.400"/></g></svg>',
'ar':'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.800" stroke-linecap="round" stroke-linejoin="round" d="M5 12h14m-6-6 6 6-6 6"/></svg>',
'al':'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.800" stroke-linecap="round" stroke-linejoin="round" d="M19 12H5m6 6-6-6 6-6"/></svg>',
'x':'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.800" stroke-linecap="round" d="m6 6 12 12M18 6 6 18"/></svg>'}

SHERBIME=[
('Përditësim i hartave','vogue-2',1638,'Harta në ekranin e një Range Rover Vogue','Hartat më të reja të Evropës në navigacionin origjinal.','përditësimi i hartave'),
('Apple CarPlay','macan-1',1638,'Apple CarPlay në ekranin e një Porsche Macan S','Aktivizim në ekranin origjinal. Te shumë modele edhe në ekran të plotë.','aktivizimi i Apple CarPlay'),
('Kodime dhe programime online','a5-1',1638,'Audi A5 me njohjen e shenjave të trafikut, kufiri 50 në ekran','Opsione shtesë, licenca dhe adaptime. Shumë prej tyre kryhen edhe online.','kodimi online'),
('Instrument tabelë digjitale','eclass-2',1638,'Instrument tabelë digjitale në Mercedes-Benz E-Class','Orët analoge ndërrohen me panel digjital dhe kodohen me veturën.','instrument tabela digjitale'),
('Video gjatë lëvizjes','video-1',1638,'Video në ekranin e një Mercedes-Benz','Modul që e mban videon aktive edhe kur vetura është në lëvizje, për pasagjerët.','moduli për video gjatë lëvizjes'),
('Konvertim nga Korea dhe Amerika','bentley-3',1638,'Menyja e Bentley Bentayga në gjuhën koreane, para konvertimit','Gjuha, hartat dhe sistemet e veturës kalojnë në versionin evropian.','konvertimi në versionin evropian'),
('Diagnostikim dhe vetura elektrike','golf-1',1080,'Ekrani i një Golf 8 me njoftimin se Travel Assist nuk punon','Diagnostikim kompjuterik për të gjitha sistemet. Servisim edhe për Tesla dhe BMW i.','diagnostikimi'),
]
sh=''
for i,(t,p,f,alt,d,q) in enumerate(SHERBIME):
    on=i==0
    sh+=f'''
        <h3 class="row{' on' if on else ''}"><button type="button" aria-expanded="{'true' if on else 'false'}" aria-controls="sh{i}">{t}{IC['ar']}</button></h3>
        <div class="panel{' on' if on else ''}" id="sh{i}"><div class="panel-in">
          {img(p,alt,'(min-width: 960px) 44vw, 92vw',full=f)}
          <p>{d}</p>
          <a class="link" href="{wa('Përshëndetje, sa kushton '+q+'?')}" target="_blank" rel="noopener">Kërkoni çmimin</a>
        </div></div>'''

HAPAT=[
('audi-1','Para konvertimit','Ekrani i një Audi me menynë e gjuhës, koreanisht dhe anglisht','Menyja ka vetëm koreanisht dhe anglisht.'),
('audi-2','Programimi','I njëjti ekran Audi, i gjelbër, me fjalën SUCCESS','Sistemi evropian u instalua me sukses.'),
('audi-3','Hartat e Evropës','Harta e Podujevës në ekranin e Audit','Navigacioni tregon rrugët e Podujevës.'),
('audi-4','Apple CarPlay','Ekrani i Audit pyet nëse do ta aktivizosh Apple CarPlay','Aktivizohet dhe lidhet me iPhone.'),
('audi-5','Pas konvertimit','Apple CarPlay me hartë satelitore në ekranin e Audit','Hartat, thirrjet dhe muzika në ekranin origjinal.'),
]
hi=''.join(f'<img class="shot{" on" if i==0 else ""}" src="img/{p}-m.webp" srcset="img/{p}-s.webp 480w, img/{p}-m.webp 960w, img/{p}.webp 1080w" sizes="(min-width: 960px) 46vw, 92vw" width="1000" height="1000" alt="{a}" loading="lazy" decoding="async">' for i,(p,t,a,d) in enumerate(HAPAT))
ht=''.join(f'<li class="step{" on" if i==0 else ""}"><h3>{t}</h3><p>{d}</p></li>' for i,(p,t,a,d) in enumerate(HAPAT))

PUNET=[
('Range Rover Vogue 2027','Aktivizim i navigacionit','vogue',2,'w7 r43',1638,'Brendësia e Range Rover Vogue me ekranin e ndezur'),
('Mercedes-Benz E-Class W213','Ndërrim i orëve analoge me panel digjital','eclass',2,'w5 r43',1638,'Orët e vjetra analoge sipër panelit të ri digjital në Mercedes E-Class'),
('Audi A5','Harta dhe njohja e shenjave të trafikut','a5',3,'w4',1638,'Audi A5 tregon kufirin 50 në panelin digjital'),
('BMW','Harta të reja dhe CarPlay në ekran të plotë','bmw',1,'w4',1080,'Apple CarPlay në ekran të plotë në një BMW'),
('Volkswagen Golf 8','Rregullim i Travel Assist dhe SOS, aktivizim i R-Line','golf',1,'w4',1080,'Ekrani i një Golf 8 me njoftimin se Travel Assist nuk punon'),
('Porsche Macan S','Navigacion, Apple CarPlay dhe video','macan',2,'w5',1638,'Apple CarPlay në Porsche Macan S'),
('Bentley Bentayga 2022','Konvertim nga Korea në Evropë','bentley',4,'w7 r43',1638,'Timoni dhe instrument tabela e Bentley Bentayga'),
('Volkswagen Passat','Apple CarPlay dhe hartat 2027','passat',1,'w4',1080,'Apple CarPlay në ekranin origjinal të një Volkswagen Passat'),
('Land Rover 2026','Aktivizim i navigacionit','rover',1,'w4',1080,'Navigacioni në ekranin e një Land Rover'),
('Mercedes-Benz W205','Konvertim nga Korea dhe panel digjital','w205',2,'w4',1080,'Paneli digjital në Mercedes-Benz W205'),
('Porsche','Konvertim i plotë nga Korea','porsche',4,'w6',1080,'Harta e Evropës brenda instrument tabelës së Porsche'),
('Mercedes-Benz','Konvertim nga Korea dhe Apple CarPlay','gle',3,'w6 r43',1638,'Apple CarPlay në ekranin e gjerë të një Mercedes-Benz'),
]
SZ={'w4':'(min-width: 960px) 30vw, 46vw','w5':'(min-width: 960px) 38vw, 92vw','w6':'(min-width: 960px) 46vw, 92vw','w7':'(min-width: 960px) 54vw, 92vw'}
pu=''
for m,j,k,n,c,f,alt in PUNET:
    h=750 if k in('bentley','vogue') else 1000
    pu+=f'''
        <button type="button" class="job {c}" data-k="{k}" data-n="{n}" data-t="{m}" data-d="{j}">
          <span class="pic">{img(k+'-1',alt,SZ[c.split()[0]],h=h,full=f)}</span>
          <span class="cap"><strong>{m}</strong><span>{j}</span></span>
        </button>'''

DEMO=[
('digi','Panel digjital','Mercedes E-Class','eclass',2,'eclass-2',1638,'Paneli digjital i montuar në Mercedes-Benz E-Class'),
('sign','Njohja e shenjave','Audi A5','a5',3,'a5-1',1638,'Audi A5 tregon kufirin 50'),
('map','Hartat e reja','BMW','bmw',1,'bmw-1',1080,'Harta e re në ekranin e një BMW'),
('cp','Apple CarPlay','Volkswagen Passat','passat',1,'passat-1',1080,'Apple CarPlay në Volkswagen Passat'),
('vid','Video gjatë lëvizjes','Mercedes-Benz','video',1,'video-1',1638,'Video në ekranin e një Mercedes-Benz'),
]
de=''.join(f'''
        <li class="opt">
          <button type="button" class="see" data-k="{k}" data-n="{n}" data-t="{c}" data-d="{t}" aria-label="Foto: {t}, {c}">{img(p,alt,'(min-width: 960px) 18vw, 22vw',full=w)}</button>
          <button type="button" class="sw" role="switch" aria-checked="false" data-f="{f}"><span><strong>{t}</strong><span>{c}</span></span><i class="tg" aria-hidden="true"></i></button>
        </li>''' for f,t,c,k,n,p,w,alt in DEMO)

VID=[('ferrari','Ferrari California T','Përditësim i hartave','Da5eGk5NPO8'),('eclass','Mercedes-Benz E-Class','Konvertim dhe panel digjital','Dfp0NPpgB9c'),('bentley','Bentley Bentayga','Konvertim nga Korea','DffT57_gZte')]
vi=''.join(f'''
        <a class="reel" href="https://www.instagram.com/reel/{c}/" target="_blank" rel="noopener">
          <video src="video/{v}.mp4" poster="video/{v}.webp" width="720" height="1280" muted loop playsinline preload="none" aria-label="{t}: {d}"></video>
          <span class="cap"><strong>{t}</strong><span>{d}</span></span>
        </a>''' for v,t,d,c in VID)

def sel(name,label,opts):
    return (f'<span class="pick"><span class="val">{opts[0][1]}</span><select name="{name}" aria-label="{label}">'+''.join(f'<option value="{v}">{t}</option>' for v,t in opts)+'</select></span>')
O=lambda *a:[(x,x) for x in a]
form=('Kam një '+sel('vetura','Marka e veturës',O('BMW','Audi','Mercedes-Benz','Volkswagen','Porsche','Land Rover','Volvo','Jaguar','Bentley','Tesla','veturë tjetër'))
 +' nga '+sel('vendi','Nga vjen vetura',O('Evropa','Korea','Amerika'))
 +' dhe kërkoj '+sel('sherbimi','Çfarë dua',O('përditësim të hartave','Apple CarPlay','panel digjital','video gjatë lëvizjes','kodim online','konvertim në Evropë','diagnostikim'))+'<span class="stop">.</span>')

pins=lambda n:''.join(f'<i style="--i:{i}"></i>' for i in range(n))
html=f'''<!DOCTYPE html>
<html lang="sq">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Coding Elektro Lenti, Podujevë | Kodim dhe elektronikë për vetura</title>
<meta name="description" content="Përditësim i hartave, Apple CarPlay, panele digjitale, kodime, diagnostikim dhe konvertime nga Korea dhe Amerika. Podujevë, 043 755 227.">
<meta name="theme-color" content="#0a2a40">
<meta property="og:type" content="website">
<meta property="og:locale" content="sq_AL">
<meta property="og:title" content="Coding Elektro Lenti, Podujevë">
<meta property="og:description" content="Kodim dhe elektronikë për vetura. Harta, Apple CarPlay, panele digjitale, diagnostikim dhe konvertime.">
<meta property="og:url" content="{LIVE}">
<meta property="og:image" content="{LIVE}img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<link rel="canonical" href="{LIVE}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/mona-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/site.css">
<script>
(function(d,w){{var h=d.documentElement;h.classList.add('js');
if(w.matchMedia('(hover: none)').matches)h.style.setProperty('--svh',w.innerHeight/100+'px');
if(!w.matchMedia('(prefers-reduced-motion: reduce)').matches&&!/[?&]nointro/.test(location.search)&&!location.hash&&!d.hidden){{h.classList.add('intro');
w.__intro=setTimeout(function(){{h.classList.remove('intro')}},6000)}}}})(document,window)
</script>
<script src="js/lenis.min.js" defer></script>
<script src="js/site.js" type="module"></script>
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"AutoRepair","name":"Coding Elektro Lenti","slogan":"Shërbim besnik, kodim i përsosur","telephone":["+38343755227","+38346170180"],"address":{{"@type":"PostalAddress","addressLocality":"Podujevë","addressCountry":"XK"}},"sameAs":["https://www.instagram.com/coding_elektro.lenti/","https://www.facebook.com/people/CodingElektroLENTI/100090622331685/"]}}
</script>
</head>
<body>
<a class="skip" href="#sherbimet">Kaloni te shërbimet</a>

<header class="top" id="top">
  <a class="brand" href="#fillimi"><img src="img/logo-white.svg" width="890" height="743" alt=""><span>Coding Elektro Lenti</span></a>
  <nav aria-label="Kryesore">
    <a href="#sherbimet">Shërbimet</a>
    <a href="#punet">Punët</a>
    <a href="#para-pas">Para dhe pas</a>
    <a href="#kontakt">Kontakti</a>
  </nav>
  <a class="btn btn-s" href="{wa('Përshëndetje, kam një pyetje për veturën time.')}" target="_blank" rel="noopener">{IC['wa']}WhatsApp</a>
</header>

<main>
  <section class="hero" id="fillimi">
    <h1><span class="ln"><span>Kodim dhe</span></span> <span class="ln"><span>elektronikë</span></span> <span class="ln"><span>për vetura</span></span></h1>

    <div class="say">
      <p>Harta të reja, Apple&nbsp;CarPlay, kodime, diagnostikim dhe konvertime nga Korea e Amerika. Në&nbsp;Podujevë.</p>
      <div class="acts">
        <a class="btn" href="{wa('Përshëndetje, kam një pyetje për veturën time.')}" target="_blank" rel="noopener">{IC['wa']}<span><span class="more">Na shkruani në </span>WhatsApp</span></a>
        <a class="btn btn-o" href="tel:+38343755227">{IC['tel']}043 755 227</a>
      </div>
    </div>

    <div class="stage">{scene(face)}</div>
  </section>

  <section class="demo" id="provoni">
    <div class="head">
      <h2>Provoni funksionet</h2>
      <p>Ndizni një funksion dhe shihni çfarë ndryshon në veturë. Fotot janë nga punët tona.</p>
    </div>
    <div class="dash" id="dash">{cluster}{screen}</div>
    <ul class="opts">{de}
    </ul>
  </section>

  <section class="services" id="sherbimet">
    <h2>Shërbimet</h2>
    <div class="menu" id="menu">{sh}
    </div>
  </section>

  <section class="works" id="punet">
    <div class="head">
      <h2>Punët tona</h2>
      <p>Klikoni një foto për ta hapur në HD.</p>
    </div>
    <div class="grid">{pu}
    </div>
  </section>

  <section class="reels" aria-labelledby="h-reels">
    <div class="head">
      <h2 id="h-reels">Video nga punishtja</h2>
      <p>Punët e reja i publikojmë në Instagram.</p>
      <a class="btn btn-d" href="https://www.instagram.com/coding_elektro.lenti/" target="_blank" rel="noopener">{IC['ig']}coding_elektro.lenti</a>
    </div>
    <div class="strip">{vi}
    </div>
  </section>

  <section class="cmp" id="para-pas">
    <div class="head">
      <h2>Para dhe pas</h2>
      <p>BMW nga Korea. Para: harta e Seulit. Pas: Apple&nbsp;CarPlay dhe harta e Podujevës.</p>
      <p class="hint">Lëvizeni vijën për të krahasuar.</p>
    </div>
    <div class="face" id="face">
        <img class="ph" src="img/hero-seul-m.webp" srcset="img/hero-seul-s.webp 480w, img/hero-seul-m.webp 960w, img/hero-seul.webp 1638w" sizes="(min-width: 960px) 50vw, 92vw" width="1000" height="1000" alt="Ekrani i një BMW nga Korea me hartën e Seulit" loading="lazy">
        <span class="tag tag-a">Para</span>
        <div class="wipe" id="wipe"><div class="wipe-in" id="wipeIn">
          <img class="ph" src="img/hero-podujeve-m.webp" srcset="img/hero-podujeve-s.webp 480w, img/hero-podujeve-m.webp 960w, img/hero-podujeve.webp 1638w" sizes="(min-width: 960px) 50vw, 92vw" width="1000" height="1000" alt="I njëjti BMW pas konvertimit, me Apple CarPlay dhe hartën e Podujevës" loading="lazy">
          <span class="tag tag-b">Pas</span>
        </div></div>
        <div class="cut" id="cut"><button type="button" class="grip" id="grip" role="slider" aria-label="Krahaso ekranin para dhe pas konvertimit" aria-valuemin="0" aria-valuemax="100" aria-valuenow="40"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="m8.500 7-5 5 5 5m7-10 5 5-5 5"/></svg></button></div>
</div>
  </section>

  <section class="track" id="konvertimi">
    <div class="pinned">
      <h2>Audi nga Korea, hap pas hapi</h2>
      <div class="shots">
        <div class="frame">{hi}</div>
        <div class="count" aria-hidden="true">{pins(5)}</div>
      </div>
      <ol class="steps">{ht}</ol>
    </div>
  </section>

  <section class="contact" id="kontakt">
    <h2>Kontakti</h2>
    <p class="lead">Zgjidhni veturën dhe shërbimin. Mesazhi hapet i gatshëm në WhatsApp.</p>
    <form id="ask" action="https://wa.me/38343755227" target="_blank">
      <p class="sentence">{form}</p>
      <button class="btn btn-l" type="submit">{IC['wa']}Dërgoni në WhatsApp</button>
    </form>
    <div class="shop">
      {img('punishtja','BMW i bardhë me kapakun hapur në punishten e Coding Elektro Lenti','(min-width: 960px) 40vw, 92vw',h=750)}
      <ul class="ways">
        <li><a href="tel:+38343755227">{IC['tel']}043 755 227</a></li>
        <li><a href="tel:+38346170180">{IC['tel']}046 170 180</a></li>
        <li><span>{IC['pin']}Podujevë, Kosovë</span></li>
        <li><a href="https://www.instagram.com/coding_elektro.lenti/" target="_blank" rel="noopener">{IC['ig']}Instagram</a></li>
        <li><a href="https://www.facebook.com/people/CodingElektroLENTI/100090622331685/" target="_blank" rel="noopener">{IC['fb']}Facebook</a></li>
      </ul>
    </div>
    <footer>
      <img src="img/logo-white.svg" width="890" height="743" alt="" loading="lazy">
      <p>Kodim dhe elektronikë për vetura, Podujevë</p>
      <button type="button" class="more-priv" data-priv>Cookies dhe privatësia</button>
      <small>© 2026 Coding Elektro Lenti</small>
      <div style="flex-basis:100%;font-size:15px;color:#fff"><devart-line heart="#22c55e"><a href="https://devart.build" target="_blank" rel="nofollow noopener">devart.build</a></devart-line><script src="js/devart-line.js" defer></script></div>
    </footer>
  </section>
</main>

<div class="bar" id="bar">
  <a class="btn btn-o" href="tel:+38343755227">{IC['tel']}Thirrni</a>
  <a class="btn" href="{wa('Përshëndetje, kam një pyetje për veturën time.')}" target="_blank" rel="noopener">{IC['wa']}WhatsApp</a>
</div>

<aside class="cookie" id="cookie" aria-label="Njoftim për cookies" hidden>
  <p>Kjo faqe nuk përdor cookies për reklama ose statistika.</p>
  <div><button type="button" class="btn btn-s" id="cookieOk">Në rregull</button><button type="button" class="more-priv" data-priv>Më shumë</button></div>
</aside>

<dialog id="priv" aria-labelledby="privT">
  <div class="sheet">
    <h2 id="privT">Cookies dhe privatësia</h2>
    <p>Kjo faqe nuk vendos cookies dhe nuk përdor mjete për statistika ose reklama.</p>
    <p>Në shfletuesin tuaj ruhet vetëm shënimi se e keni mbyllur njoftimin për cookies. Mund ta fshini kur të doni, nga cilësimet e shfletuesit.</p>
    <p>Faqja qëndron në serverët e GitHub Pages. GitHub mund ta regjistrojë adresën IP të vizitorëve për arsye sigurie.</p>
    <p>Kur hapni WhatsApp, Instagram ose Facebook nga kjo faqe, vlejnë rregullat e tyre të privatësisë.</p>
    <p>Për pyetje: <a href="tel:+38343755227">043 755 227</a>.</p>
    <button type="button" class="btn" id="privX">Mbyllni</button>
  </div>
</dialog>

<dialog id="view" aria-label="Fotot në HD">
  <div class="v-pic"><img id="vImg" alt=""></div>
  <div class="v-foot">
    <div class="v-txt"><strong id="vT"></strong><span id="vD"></span></div>
    <div class="v-pins" id="vPins" aria-hidden="true"></div>
    <div class="v-nav">
      <button type="button" id="vPrev" aria-label="Foto e kaluar">{IC['al']}</button>
      <button type="button" id="vNext" aria-label="Foto tjetër">{IC['ar']}</button>
      <button type="button" id="vX" aria-label="Mbyllni">{IC['x']}</button>
    </div>
  </div>
</dialog>
</body>
</html>
'''
open('index.html','w',encoding='utf-8',newline='\n').write(html)
