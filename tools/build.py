#!/usr/bin/env python3
"""Build the Emily's Apple Puffs demo as one self-contained HTML file."""
import base64, hashlib, html, pathlib

W = pathlib.Path(__file__).parent / "src"
OUT = pathlib.Path(__file__).parent.parent / "index.html"

def b64(p):
    return base64.b64encode((W / p).read_bytes()).decode()

STAND = "data:image/jpeg;base64," + b64("stand_1400.jpg")

PHONE = "631-965-0622"
TEL = "+16319650622"
EMAIL = "emilysapplepuffs@yahoo.com"
IG = "https://www.instagram.com/emilysapplepuffs/"

def apple(size=48, cls="apple"):
    dots = []
    for row, y in enumerate(range(46, 98, 9)):
        off = 0 if row % 2 == 0 else 4.5
        for x in range(int(22 + off), 82, 9):
            dots.append(f'<circle cx="{x}" cy="{y}" r="1.9"/>')
    return f'''<svg class="{cls}" width="{size}" height="{size}" viewBox="0 0 100 104" aria-hidden="true" focusable="false">
<defs><clipPath id="ap{size}"><path d="M50 34c-8-7-22-8-31 0-10 9-11 27-5 43 6 17 17 25 27 25 4 0 6-2 9-2s5 2 9 2c10 0 21-8 27-25 6-16 5-34-5-43-9-8-23-7-31 0z"/></clipPath></defs>
<path d="M50 34c-8-7-22-8-31 0-10 9-11 27-5 43 6 17 17 25 27 25 4 0 6-2 9-2s5 2 9 2c10 0 21-8 27-25 6-16 5-34-5-43-9-8-23-7-31 0z" fill="#E1261C"/>
<g clip-path="url(#ap{size})" fill="#FF9AA8" opacity=".85">{''.join(dots)}</g>
<path d="M50 35c1-10 4-19 10-26" stroke="#6B3E1F" stroke-width="6" stroke-linecap="round" fill="none"/>
<path d="M46 22C36 22 26 15 24 4c11-1 22 6 22 18z" fill="#3FA34D"/>
</svg>'''

MENU = [
    ("Apple Puffs", "Our namesake treat. Fried fresh right at the stand and served hot.", True),
    ("Zeppoles", "Hot Italian zeppoles, by the bag or the baker's dozen.", True),
    ("Funnel Cakes", "The fair classic, made to order.", True),
    ("Fried Oreos", "Crispy outside, soft and melty inside.", False),
    ("Fried Twinkies", "A carnival favorite you have to try once.", False),
    ("Fried Rainbow Cookies", "The Italian bakery cookie, fried.", False),
    ("Fried PB&amp;J", "Peanut butter and jelly, fried golden.", False),
    ("Churros", "Cinnamon-sugar churros.", False),
    ("Soft Pretzels", "Warm and salty.", False),
    ("Cotton Candy", "Spun fresh for the kids (and the grown-ups).", False),
    ("Ice Cold Drinks", "Soda and assorted drinks.", False),
]

EVENTS = [
    ("Sat", "May", "16", "Spring Street Fair", "Downtown main street", "11:00 AM – 6:00 PM"),
    ("Sun", "Jun", "7", "Church Feast &amp; Carnival", "Church grounds", "5:00 PM – 10:00 PM"),
    ("Sat", "Jun", "27", "Summer Block Party", "Town park", "12:00 PM – 5:00 PM"),
    ("Fri", "Jul", "3", "Fourth of July Fair", "Fairgrounds", "4:00 PM – 10:00 PM"),
]

def menu_html():
    rows = []
    for name, desc, star in MENU:
        tag = '<span class="tag">Fan favorite</span>' if star else ""
        rows.append(f'<li class="mi"><div><h3>{name}{tag}</h3><p>{desc}</p></div></li>')
    return "\n".join(rows)

def events_html():
    out = []
    for dow, mon, day, title, where, time in EVENTS:
        out.append(f'''<li class="ev">
  <div class="ev-date"><span class="dow">{dow}</span><span class="md">{mon}<br>{day}</span></div>
  <div class="ev-what"><h3>{title}</h3><p>{where}</p></div>
  <div class="ev-when"><p class="t">{time}</p></div>
</li>''')
    return "\n".join(out)

JS = r"""
(function(){
  var y=document.getElementById('yr'); if(y) y.textContent=new Date().getFullYear();
  var nav=document.getElementById('nav'), btn=document.getElementById('menuBtn');
  if(btn){btn.addEventListener('click',function(){var o=nav.classList.toggle('open');btn.setAttribute('aria-expanded',o?'true':'false');});
    nav.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){nav.classList.remove('open');btn.setAttribute('aria-expanded','false');});});}
  var f=document.getElementById('partyForm'), msg=document.getElementById('formMsg');
  if(f){f.addEventListener('submit',function(e){
    e.preventDefault();
    if(f.querySelector('[name=company_site]').value){return;}
    var ok=true;
    f.querySelectorAll('[required]').forEach(function(el){
      var bad=!el.value.trim()||(el.type==='email'&&!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(el.value));
      el.setAttribute('aria-invalid',bad?'true':'false'); if(bad) ok=false;});
    if(!ok){msg.className='form-msg err';msg.textContent='Please fill in the highlighted fields.';return;}
    var b=f.querySelector('button[type=submit]'); b.disabled=true; b.textContent='Sending...';
    setTimeout(function(){f.reset();b.disabled=false;b.textContent='Send My Party Request';
      msg.className='form-msg ok';msg.textContent='Thanks! Joe will get back to you soon. (Demo only: on the live site this goes straight to Emily\'s email.)';},700);
  });}
})();
"""
JS_HASH = base64.b64encode(hashlib.sha256(JS.encode()).digest()).decode()

CSS = r"""
:root{--red:#D7261E;--red-d:#A9170F;--red-l:#FDECEA;--cream:#FFF8EF;--ink:#231A16;--muted:#6E625B;--line:#EADFD3;--green:#2F8A3E;--pink:#FF9AA8;--r:14px}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;scroll-padding-top:84px}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important}}
body{font-family:Montserrat,system-ui,-apple-system,"Segoe UI",Arial,sans-serif;color:var(--ink);background:var(--cream);line-height:1.6;font-size:17px}
img{max-width:100%;height:auto;display:block}
a{color:inherit}
.wrap{max-width:1140px;margin:0 auto;padding:0 24px}
h1,h2,.brand-name,.mi h3,.ev-what h3,.btn{font-family:"Archivo Black",Impact,"Arial Black",sans-serif;font-weight:400;letter-spacing:.01em}
:focus-visible{outline:3px solid #FFB703;outline-offset:3px;border-radius:6px}
.skip{position:absolute;left:-999px;top:8px;background:#fff;padding:8px 14px;border-radius:8px;z-index:99}
.skip:focus{left:12px}
/* announcement */
.announce{background:var(--ink);color:#fff;text-align:center;font-size:14px;padding:9px 16px}
.announce a{color:#FFD3CF;font-weight:700;text-decoration:none;white-space:nowrap}
/* header */
header.site{background:var(--red);position:sticky;top:0;z-index:50;box-shadow:0 2px 0 rgba(0,0,0,.08),0 8px 20px rgba(120,10,5,.18)}
.bar{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:76px}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;color:#fff}
.brand .apple{background:#fff;border-radius:50%;padding:5px;width:52px;height:52px;box-shadow:0 2px 6px rgba(0,0,0,.18)}
.brand-name{font-size:21px;line-height:1.05;text-transform:uppercase}
.brand-name small{display:block;font-family:Montserrat,sans-serif;font-weight:600;font-size:11px;letter-spacing:.14em;opacity:.9}
nav.main ul{display:flex;gap:26px;list-style:none;align-items:center}
nav.main a{color:#fff;text-decoration:none;font-weight:600;font-size:15px;text-transform:uppercase;letter-spacing:.04em;padding:6px 0;border-bottom:2px solid transparent}
nav.main a:hover{border-color:#fff}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;border-radius:999px;padding:15px 30px;font-size:15px;text-transform:uppercase;text-decoration:none;border:0;cursor:pointer;transition:transform .15s ease,box-shadow .15s ease,background .15s ease;min-height:48px}
.btn:active{transform:translateY(1px)}
.btn-white{background:#fff;color:var(--ink);box-shadow:4px 4px 0 var(--ink)}
.btn-white:hover{box-shadow:6px 6px 0 var(--ink);transform:translate(-1px,-1px)}
.btn-red{background:var(--red);color:#fff;box-shadow:4px 4px 0 var(--ink)}
.btn-red:hover{background:var(--red-d);box-shadow:6px 6px 0 var(--ink);transform:translate(-1px,-1px)}
.btn-ghost{background:transparent;color:#fff;border:2px solid #fff}
.btn-ghost:hover{background:rgba(255,255,255,.14)}
.menu-btn{display:none;background:none;border:2px solid #fff;color:#fff;border-radius:10px;width:46px;height:46px;font-size:22px;cursor:pointer}
/* hero */
.hero{position:relative;color:#fff;background:#3a1c14 var(--stand) center 45%/cover no-repeat;min-height:min(78vh,700px);display:flex;align-items:center}
.hero::before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(25,10,6,.88) 0%,rgba(25,10,6,.7) 45%,rgba(25,10,6,.5) 100%)}
.hero .wrap{position:relative;padding-top:72px;padding-bottom:72px;width:100%}
.hero .kicker{display:inline-block;background:var(--red);padding:6px 14px;border-radius:999px;font-weight:700;font-size:13px;letter-spacing:.12em;text-transform:uppercase}
.hero h1{font-size:clamp(38px,6.4vw,72px);line-height:1.02;text-transform:uppercase;margin:18px 0 16px;max-width:12ch}
.hero p.lead{font-size:clamp(17px,2vw,20px);max-width:36ch;color:#F6E9E2}
.hero .ctas{display:flex;gap:16px;flex-wrap:wrap;margin-top:30px}
.tricolor{height:8px;background:linear-gradient(90deg,#2F8A3E 0 33.3%,#fff 33.3% 66.6%,var(--red) 66.6%)}
/* sections */
section{padding:88px 0}
.eyebrow{color:var(--red);font-weight:700;font-size:14px;letter-spacing:.14em;text-transform:uppercase}
h2{font-size:clamp(30px,4.2vw,44px);line-height:1.08;text-transform:uppercase;color:var(--red);margin:8px 0 14px}
.sub{color:var(--muted);max-width:58ch}
/* events */
#where{background:#fff}
.events{list-style:none;margin-top:36px;border-top:1px solid var(--line)}
.ev{display:grid;grid-template-columns:120px 1fr auto;gap:24px;align-items:center;padding:24px 4px;border-bottom:1px solid var(--line)}
.ev-date .dow{display:block;font-weight:700;color:var(--muted);font-size:14px;text-transform:uppercase;letter-spacing:.08em}
.ev-date .md{display:block;color:var(--red);font-size:30px;line-height:1.1;font-weight:600}
.ev-what h3{font-size:21px;text-transform:uppercase}
.ev-what p,.ev-when p{color:var(--muted)}
.ev-when .t{font-weight:700;color:var(--ink);text-align:right;white-space:nowrap}
.note{margin-top:22px;background:var(--red-l);border-left:4px solid var(--red);padding:14px 18px;border-radius:10px;font-size:15px;color:#5a2a25}
.ig-row{display:flex;gap:16px;align-items:center;flex-wrap:wrap;margin-top:28px}
/* story cards */
.cards{display:grid;grid-template-columns:1fr 1fr;gap:32px;margin-top:40px}
.card{background:#fff;border-radius:var(--r);overflow:hidden;box-shadow:0 1px 2px rgba(60,20,10,.06),0 12px 30px rgba(60,20,10,.08)}
.card .ph{aspect-ratio:16/9;background:#eee center/cover no-repeat}
.card .ph.art{background:var(--red) radial-gradient(circle at 30% 30%,#E8443A 0,transparent 60%);display:flex;align-items:center;justify-content:center}
.art-apple{background:#fff;border-radius:50%;padding:18px;box-shadow:0 10px 30px rgba(0,0,0,.25)}
.card .ph.stand{background-image:var(--stand);background-position:center 70%}
.card .body{padding:28px 30px 32px}
.card h3{font-family:"Archivo Black",sans-serif;font-weight:400;font-size:24px;text-transform:uppercase;margin-bottom:10px}
.card p{color:var(--muted)}
/* menu */
#menu{background:var(--red);color:#fff;position:relative;overflow:hidden}
#menu h2{color:#fff}
#menu .sub{color:#FFE1DD}
#menu .eyebrow{color:#FFD3CF}
.menu-grid{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:0 56px;margin-top:40px}
.mi{padding:20px 0;border-bottom:1px dashed rgba(255,255,255,.35)}
.mi h3{font-size:22px;text-transform:uppercase;display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.mi p{color:#FFE7E3;font-size:16px}
.tag{font-family:Montserrat,sans-serif;font-weight:700;font-size:11px;letter-spacing:.1em;background:#fff;color:var(--red);padding:3px 9px;border-radius:999px}
.menu-foot{margin-top:28px;color:#FFE1DD;font-size:15px}
#menu .apple.bg{position:absolute;right:-70px;bottom:-60px;width:340px;height:340px;opacity:.12}
/* parties */
.party{display:grid;grid-template-columns:1fr 1.15fr;gap:56px;align-items:start}
.party ul.why{list-style:none;margin:24px 0 0;display:grid;gap:14px}
.party ul.why li{display:flex;gap:12px;align-items:flex-start}
.party ul.why li svg{flex:none;margin-top:3px}
form.f{background:#fff;border-radius:var(--r);padding:32px;box-shadow:0 1px 2px rgba(60,20,10,.06),0 18px 40px rgba(60,20,10,.1)}
.f h3{font-family:"Archivo Black",sans-serif;font-weight:400;font-size:22px;text-transform:uppercase;margin-bottom:4px}
.f .hint{color:var(--muted);font-size:14px;margin-bottom:20px}
.row{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.fld{display:flex;flex-direction:column;gap:6px;margin-bottom:16px}
.fld label{font-weight:600;font-size:14px}
.fld label .req{color:var(--red)}
.fld input,.fld select,.fld textarea{font:inherit;font-size:16px;padding:12px 14px;border:1.5px solid #D9CCC0;border-radius:10px;background:#FFFCF8;color:var(--ink);min-height:48px}
.fld textarea{min-height:110px;resize:vertical}
.fld input:focus,.fld select:focus,.fld textarea:focus{border-color:var(--red);outline:3px solid rgba(215,38,30,.18);outline-offset:0}
[aria-invalid=true]{border-color:var(--red)!important;background:#FFF3F1!important}
fieldset{border:0;margin-bottom:18px}
legend{font-weight:600;font-size:14px;margin-bottom:8px}
.checks{display:flex;flex-wrap:wrap;gap:8px}
.checks label{display:inline-flex;align-items:center;gap:8px;border:1.5px solid #D9CCC0;border-radius:999px;padding:8px 14px;font-size:14px;cursor:pointer;background:#FFFCF8;min-height:40px}
.checks input{accent-color:var(--red);width:16px;height:16px}
.hp{position:absolute;left:-5000px;width:1px;height:1px;overflow:hidden}
.form-msg{margin-top:14px;font-weight:600;font-size:15px}
.form-msg.ok{color:var(--green)}
.form-msg.err{color:var(--red)}
.f .btn{width:100%}
/* contact */
#contact{background:#fff}
.contact-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;margin-top:36px}
.cbox{border:1px solid var(--line);border-radius:var(--r);padding:26px;background:var(--cream)}
.cbox h3{font-size:14px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin-bottom:6px}
.cbox a{font-weight:700;font-size:19px;text-decoration:none;color:var(--ink);overflow-wrap:anywhere}
.cbox a.em{font-size:16px}
.cbox a:hover{color:var(--red)}
.cbox p{color:var(--muted);font-size:15px;margin-top:4px}
footer.site{background:var(--ink);color:#D8CCC4;padding:40px 0;font-size:14px}
footer.site .wrap{display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;align-items:center}
footer.site .brand{color:#fff}
footer.site .brand .apple{width:42px;height:42px}
footer.site .brand-name{font-size:17px}
footer.site a{color:#fff}
/* mobile dock */
.dock{display:none}
@media (max-width:900px){
  .menu-btn{display:inline-flex;align-items:center;justify-content:center}
  .bar .btn-white{display:none}
  nav.main{position:absolute;left:0;right:0;top:100%;background:var(--red-d);display:none;box-shadow:0 12px 20px rgba(0,0,0,.2)}
  nav.main.open{display:block}
  nav.main ul{flex-direction:column;gap:0;padding:8px 24px 16px}
  nav.main li{width:100%}
  nav.main a{display:block;padding:14px 0;border-bottom:1px solid rgba(255,255,255,.15)}
  .cards,.party,.contact-grid{grid-template-columns:1fr}
  .menu-grid{grid-template-columns:1fr}
  .ev{grid-template-columns:78px 1fr;gap:6px 16px}
  .ev-when{grid-column:2}
  .ev-when .t{text-align:left}
  .ev-date .md{font-size:24px}
  section{padding:64px 0}
  footer.site{padding-bottom:110px}
  .dock{display:grid;grid-template-columns:1fr 1fr;gap:10px;position:fixed;left:0;right:0;bottom:0;padding:10px 12px calc(10px + env(safe-area-inset-bottom));background:rgba(255,248,239,.97);border-top:1px solid var(--line);z-index:60;box-shadow:0 -6px 18px rgba(0,0,0,.08)}
  .dock .btn{padding:12px 10px;font-size:14px;box-shadow:none}
  .dock .btn-call{background:var(--ink);color:#fff}
}
@media (max-width:520px){
  .row{grid-template-columns:1fr}
  .brand-name{font-size:17px}
  .brand .apple{width:44px;height:44px}
  form.f{padding:22px}
  .hero .ctas .btn{width:100%}
  .wrap{padding:0 18px}
}
"""

CHECK = '<svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="11" fill="#D7261E"/><path d="M7 12.5l3.2 3.2L17 9" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'

TREATS = ["Apple Puffs", "Zeppoles", "Funnel Cakes", "Fried Oreos", "Churros", "Cotton Candy", "Soft Pretzels", "Everything!"]

CSP = ("default-src 'none'; "
       f"script-src 'sha256-{JS_HASH}'; "
       "style-src 'unsafe-inline' https://fonts.googleapis.com; "
       "font-src https://fonts.gstatic.com; "
       "img-src data:; "
       "form-action 'none'; base-uri 'none'")

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{html.escape(CSP)}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="robots" content="noindex, nofollow">
<title>Emily's Apple Puffs | Apple Puffs, Zeppoles &amp; Funnel Cakes on Long Island</title>
<meta name="description" content="Emily's Apple Puffs brings hot apple puffs, zeppoles, funnel cakes, fried Oreos and more to fairs, feasts and private parties on Long Island. Book us for your next party.">
<meta name="theme-color" content="#D7261E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo+Black&family=Montserrat:wght@400;500;600;700&display=swap">
<style>
:root{{--stand:url("{STAND}")}}
{CSS}
</style>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="announce">Now booking parties &amp; events for 2027 &middot; <a href="tel:{TEL}">Call {PHONE}</a></div>
<header class="site">
  <div class="wrap bar">
    <a class="brand" href="#top" aria-label="Emily's Apple Puffs, back to top">{apple(52)}<span class="brand-name">Emily's<br>Apple Puffs<small>We do parties!</small></span></a>
    <nav class="main" id="nav" aria-label="Main">
      <ul>
        <li><a href="#top">Home</a></li>
        <li><a href="#menu">Menu</a></li>
        <li><a href="#where">Where We'll Be</a></li>
        <li><a href="#parties">Parties</a></li>
        <li><a href="#contact">Contact</a></li>
      </ul>
    </nav>
    <a class="btn btn-white" href="#parties">Book a Party</a>
    <button class="menu-btn" id="menuBtn" aria-controls="nav" aria-expanded="false" aria-label="Open menu">&#9776;</button>
  </div>
</header>

<main id="main">
<section class="hero" id="top" aria-label="Welcome" style="padding:0">
  <div class="wrap">
    <span class="kicker">Fresh fried treats on the road</span>
    <h1>Hot &amp; Fresh Apple Puffs</h1>
    <p class="lead">Apple puffs, zeppoles, funnel cakes, fried Oreos and more, made fresh at fairs, feasts and festivals across Long Island.</p>
    <div class="ctas">
      <a class="btn btn-red" href="#parties">Book Us for a Party</a>
      <a class="btn btn-ghost" href="#where">Where We'll Be</a>
    </div>
  </div>
</section>
<div class="tricolor" role="presentation"></div>

<section id="where" aria-labelledby="where-h">
  <div class="wrap">
    <p class="eyebrow">Come find us</p>
    <h2 id="where-h">Where We'll Be</h2>
    <p class="sub">Look for the red and white stand with the Apple Puffs sign. Here's where we're setting up next.</p>
    <ul class="events">
{events_html()}
    </ul>
    <p class="note"><strong>Demo note:</strong> these are sample dates. On the live site, Joe can add and remove event dates himself from his phone, so customers always know where to find you.</p>
    <div class="ig-row">
      <a class="btn btn-red" href="{IG}" target="_blank" rel="noopener noreferrer">Follow @emilysapplepuffs</a>
      <span class="sub">for same-day updates and specials</span>
    </div>
  </div>
</section>

<section id="about" aria-labelledby="about-h">
  <div class="wrap">
    <p class="eyebrow">Fair food done right</p>
    <h2 id="about-h">Experience Emily's</h2>
    <div class="cards">
      <article class="card">
        <div class="ph art" aria-hidden="true">{apple(150, "apple art-apple")}</div>
        <div class="body">
          <h3>Made Fresh, Served Hot</h3>
          <p>Everything is fried right at the stand and handed to you hot, the way fair food should be. Grab a bag of zeppoles, a funnel cake, or try our namesake apple puffs.</p>
        </div>
      </article>
      <article class="card">
        <div class="ph stand" role="img" aria-label="The red and white striped Emily's Apple Puffs stand set up at an event"></div>
        <div class="body">
          <h3>We Do Parties!</h3>
          <p>Bring the whole stand to your birthday, block party, school fair, church feast or company picnic. We set up, serve your guests, and clean up when it's over.</p>
        </div>
      </article>
    </div>
  </div>
</section>

<section id="menu" aria-labelledby="menu-h">
  {apple(340, "apple bg")}
  <div class="wrap" style="position:relative">
    <p class="eyebrow">What's frying</p>
    <h2 id="menu-h">Our Menu</h2>
    <p class="sub">The full Emily's lineup. Menu can vary by event.</p>
    <ul class="menu-grid">
{menu_html()}
    </ul>
    <p class="menu-foot">Prices are posted at the stand. Booking a party? We'll put together a menu just for your guests.</p>
  </div>
</section>

<section id="parties" aria-labelledby="parties-h">
  <div class="wrap party">
    <div>
      <p class="eyebrow">Book Emily's</p>
      <h2 id="parties-h">We Do Parties!</h2>
      <p class="sub">Tell us about your event and we'll get back to you with availability and a quote.</p>
      <ul class="why">
        <li>{CHECK}<span><strong>Birthdays &amp; block parties</strong><br><span class="sub">The treat table your guests will talk about.</span></span></li>
        <li>{CHECK}<span><strong>School &amp; church events</strong><br><span class="sub">Fairs, carnivals, feasts and fundraisers.</span></span></li>
        <li>{CHECK}<span><strong>Company picnics</strong><br><span class="sub">An easy crowd-pleaser for staff and families.</span></span></li>
        <li>{CHECK}<span><strong>Rather talk?</strong><br><span class="sub">Call or text Joe at <a href="tel:{TEL}">{PHONE}</a>.</span></span></li>
      </ul>
    </div>
    <form class="f" id="partyForm" novalidate aria-labelledby="form-h">
      <h3 id="form-h">Party Request</h3>
      <p class="hint">Takes about a minute. <span aria-hidden="true">*</span> = required</p>
      <div class="hp" aria-hidden="true"><label for="company_site">Leave this empty</label><input id="company_site" name="company_site" tabindex="-1" autocomplete="off"></div>
      <div class="row">
        <div class="fld"><label for="nm">Your name <span class="req">*</span></label><input id="nm" name="name" required maxlength="80" autocomplete="name"></div>
        <div class="fld"><label for="ph">Phone <span class="req">*</span></label><input id="ph" name="phone" type="tel" required maxlength="20" autocomplete="tel"></div>
      </div>
      <div class="fld"><label for="em">Email <span class="req">*</span></label><input id="em" name="email" type="email" required maxlength="120" autocomplete="email"></div>
      <div class="row">
        <div class="fld"><label for="dt">Event date <span class="req">*</span></label><input id="dt" name="date" type="date" required></div>
        <div class="fld"><label for="gs">How many guests?</label><select id="gs" name="guests"><option value="">Choose one</option><option>Under 50</option><option>50 to 100</option><option>100 to 250</option><option>250+</option></select></div>
      </div>
      <div class="row">
        <div class="fld"><label for="tw">Town <span class="req">*</span></label><input id="tw" name="town" required maxlength="60"></div>
        <div class="fld"><label for="ty">Type of event</label><select id="ty" name="type"><option value="">Choose one</option><option>Birthday</option><option>Block party</option><option>School / church event</option><option>Company event</option><option>Wedding / shower</option><option>Other</option></select></div>
      </div>
      <fieldset>
        <legend>What treats would you like?</legend>
        <div class="checks">{''.join(f'<label><input type="checkbox" name="treats" value="{t}">{t}</label>' for t in TREATS)}</div>
      </fieldset>
      <div class="fld"><label for="ms">Anything else?</label><textarea id="ms" name="message" maxlength="1000"></textarea></div>
      <button class="btn btn-red" type="submit">Send My Party Request</button>
      <p class="form-msg" id="formMsg" role="status" aria-live="polite"></p>
    </form>
  </div>
</section>

<section id="contact" aria-labelledby="contact-h">
  <div class="wrap">
    <p class="eyebrow">Say hello</p>
    <h2 id="contact-h">Contact Us</h2>
    <p class="sub">Questions, bookings or event invitations, we'd love to hear from you.</p>
    <div class="contact-grid">
      <div class="cbox"><h3>Call or text</h3><a href="tel:{TEL}">{PHONE}</a><p>Ask for Joe</p></div>
      <div class="cbox"><h3>Email</h3><a class="em" href="mailto:{EMAIL}">{EMAIL}</a><p>We reply as soon as we can</p></div>
      <div class="cbox"><h3>Instagram</h3><a href="{IG}" target="_blank" rel="noopener noreferrer">@emilysapplepuffs</a><p>Where we'll be, posted first</p></div>
    </div>
  </div>
</section>
</main>

<footer class="site">
  <div class="wrap">
    <a class="brand" href="#top">{apple(42)}<span class="brand-name">Emily's Apple Puffs</span></a>
    <p>&copy; <span id="yr">2026</span> Emily's Apple Puffs &middot; Serving Long Island</p>
    <p>Demo by Island Pixel Studios</p>
  </div>
</footer>

<div class="dock" aria-label="Quick actions">
  <a class="btn btn-call" href="tel:{TEL}">Call Joe</a>
  <a class="btn btn-red" href="#parties">Book a Party</a>
</div>
<script>{JS}</script>
</body>
</html>
"""

OUT.write_text(page, encoding="utf-8")
print(OUT, len(page) // 1024, "KB")
