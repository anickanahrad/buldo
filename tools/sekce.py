# Sekce homepage: hero slider s buldokem, rozsvěcení textu, skládané karty
# „Začít je snadné“, „Pro koho je BULDO“ a reference. Používá tools/build.py.

def hero_slider(header_html, star, register, marquee_html):
    return f'''<section class="hero hero-slider" id="hero" aria-roledescription="karusel" aria-label="Úvodní bannery">
  {header_html}
  <div class="hero-slide is-active" data-slide="0" role="group" aria-roledescription="snímek" aria-label="1 ze 2">
    <video class="hero-video" src="assets/video/herovideo.mp4" data-mobile="assets/video/herovideo-mobil.mp4" poster="assets/img/hero-poster.jpg" autoplay muted loop playsinline aria-hidden="true"></video>
    <div class="hero-content">
      <div class="hero-rating"><span class="stars" aria-hidden="true">{star * 5}</span><span>5.0</span><span class="sr-only">hodnocení 5 z 5</span></div>
      <h1 id="hero-title">Celá stavba<br>v jedné aplikaci</h1>
      <p class="hero-lead">Celá stavba v telefonu. Deník, vícepráce, fotky i lidé na jednom místě.</p>
      <div class="hero-cta"><a class="btn btn-yellow" href="{register}">Vyzkoušet zdarma</a><a class="btn btn-outline-light" href="#funkce">Jak to funguje?</a></div>
    </div>
  </div>
  <div class="hero-slide hero-buldok" data-slide="1" role="group" aria-roledescription="snímek" aria-label="2 ze 2" aria-hidden="true">
    <div class="buldok-glow" aria-hidden="true"></div>
    <div class="buldok-visual" aria-hidden="true">
      <picture class="buldok-photo"><source media="(max-width: 960px)" srcset="assets/img/buldok-sm.jpg"><img src="assets/img/buldok.jpg" alt="" width="1000" height="908" loading="lazy" decoding="async"></picture>
    </div>
    <div class="hero-content">
      <h2 class="buldok-title">Hlídací pes<br><span>pro váš projekt.</span></h2>
      <p class="hero-lead">Nepustí jediný zápis, hlídá termíny i vícepráce a nikdy neusne. Vaše stavba je v dobrých tlapách.</p>
      <div class="hero-cta"><a class="btn btn-yellow" href="{register}">Vyzkoušet zdarma</a><a class="btn btn-outline-light" href="#reference">Kdo už s námi staví</a></div>
    </div>
  </div>
  <div class="hero-logos"><p>Firmy, které důvěřují aplikaci BULDO:</p>{marquee_html}</div>
  <div class="hero-dots" role="tablist" aria-label="Vybrat banner">
    <button type="button" role="tab" aria-selected="true" aria-label="Banner 1: Celá stavba v jedné aplikaci"><i></i></button>
    <button type="button" role="tab" aria-selected="false" aria-label="Banner 2: Hlídací pes pro váš projekt"><i></i></button>
  </div>
</section>'''

STATEMENT_WORDS = ("Papírový deník se ztrácí, mokne a nikdo neví, kde zrovna je. "
                   "S BULDO máte každý zápis, fotku i podpis na jednom místě. "
                   "Vždy po ruce. Vždy podepsané. Vždy v bezpečí.")

def statement():
    words = "".join(f'<span class="w">{w}</span> ' for w in STATEMENT_WORDS.split())
    return f'''<section class="statement" aria-label="BULDO v jedné větě">
    <div class="statement-sticky"><p class="statement-text">{words}</p></div>
  </section>'''

CHECK_I = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 8.5l3 3 6-7" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'

UI_SITE = f'''<div class="ui">
  <p class="ui-title">Nová stavba</p>
  <label class="ui-field"><span>Název stavby</span><b data-type="Rodinný dům Klínovec"></b></label>
  <label class="ui-field"><span>Adresa</span><b data-type="Klínovec 12, Loučná pod Klínovcem" data-delay="1500"></b></label>
  <div class="ui-row ui-pop" style="--d:3.2s"><span class="ui-chip ok">{CHECK_I}GPS 50,39° N · 12,97° E</span><span class="ui-chip">Počasí se načítá samo</span></div>
  <span class="ui-btn ui-pop" style="--d:3.8s">Založit stavbu</span>
</div>'''

PEOPLE = [("PN", "Petr Novák", "Stavbyvedoucí"), ("JM", "Ing. Jana Malá", "Technický dozor"), ("MK", "Martin Král", "Investor")]
UI_TEAM = '<div class="ui"><p class="ui-title">Uživatelé stavby</p>' + \
  '<label class="ui-field ui-invite"><span>Pozvat e-mailem</span><b data-type="m.kral@email.cz"></b></label>' + \
  "".join(f'<div class="ui-person ui-pop" style="--d:{1.6 + i * .45:.2f}s"><span class="ui-av">{ini}</span><span><b>{n}</b><small>{r}</small></span><span class="ui-chip ok">{CHECK_I}Připojen</span></div>' for i, (ini, n, r) in enumerate(PEOPLE)) + \
  '</div>'

UI_SIGN = f'''<div class="ui">
  <p class="ui-title">Stavební deník · 14. 10.</p>
  <div class="ui-entry"><span>Provedená práce</span><b data-type="Betonáž základů dokončena, 4 pracovníci."></b></div>
  <div class="ui-row ui-pop" style="--d:2.4s"><span class="ui-chip">14 °C · polojasno</span><span class="ui-thumbs"><i></i><i></i><i></i><em>+3</em></span></div>
  <div class="ui-sign ui-pop" style="--d:3s"><svg viewBox="0 0 220 56" aria-hidden="true"><path d="M6 40c14-22 22-30 28-24s-10 26 0 26 18-30 26-28-2 22 8 22 14-18 22-18 4 14 14 14 16-12 30-14 40 4 74-2" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg><span class="ui-chip ok">{CHECK_I}Podepsáno kvalifikovaným podpisem</span></div>
</div>'''

STEPS = [
    ("01", "Založte stavbu", "Název, adresa a máte hotovo. Počasí se do deníku načítá samo podle GPS stavby.", "Za 2 minuty", UI_SITE),
    ("02", "Pozvěte tým", "Stavbyvedoucí, TDS i investor. Každý vidí jen to, co má, a za neaktivní uživatele neplatíte.", "Bez školení", UI_TEAM),
    ("03", "Zapisujte a podepisujte", "Zápis z telefonu přímo na stavbě, fotky s místem pořízení a kvalifikovaný elektronický podpis.", "Podle legislativy ČR", UI_SIGN),
]

def steps():
    cards = "".join(f'''<article class="step" style="--i:{i}">
      <div class="step-text"><span class="step-no">{n}</span><h3>{t}</h3><p>{d}</p></div>
      <div class="step-media" aria-hidden="true">{ui}</div>
    </article>''' for i, (n, t, d, tag, ui) in enumerate(STEPS))
    return f'''<section class="steps" aria-labelledby="steps-title">
  <h2 class="h-section" id="steps-title">Začít je snadné</h2>
  <p class="steps-lead">Tři kroky a vaše první stavba běží v BULDO.</p>
  <div class="steps-stack">{cards}</div>
</section>'''

QUOTES = [
    ("Musíme uznat, že nás aplikace pro řízení staveb Buldo.cz příjemně překvapila. Ušetřila nám spoustu času i práce a zlepšila komunikaci s týmem i zákazníky.",
     "Ing. Miroslav Kunca", "CEO", "MK"),
    ("Používáme na zakázku vytvořený Montážní deník VEKRA. Máme díky němu kompletní digitální přehled o montážích a informace s montážními četami nám konečně tečou bez zádrhelů.",
     "Jakub Veselý DiS.", "Manažer vnitřních procesů a plánování montáží, VEKRA", "JV"),
    ("Hledali jsme moderní a účinný nástroj pro správu a dokumentaci našich stavebních projektů. Rychle vidíme, jak zakázky postupují, a lépe se koordinujeme.",
     "Jiří Šimáček", "jednatel společnosti", "JŠ"),
]

def references(logos):
    cards = "".join(f'''<figure class="quote" data-i="{i}">
      <div class="quote-stars" aria-hidden="true">★★★★★</div>
      <blockquote>„{q}“</blockquote>
      <figcaption><span class="avatar">{ini}</span><span><b>{name}</b><small>{role}</small></span></figcaption>
    </figure>''' for i, (q, name, role, ini) in enumerate(QUOTES))
    row = "".join(f'<img src="assets/img/{l}" alt="" loading="lazy">' for l in logos)
    row_rev = "".join(f'<img src="assets/img/{l}" alt="" loading="lazy">' for l in reversed(logos))
    return f'''<section class="refs" id="reference" aria-labelledby="refs-title">
  <h2 class="h-section" id="refs-title">Staví s námi stovky firem</h2>
  <p class="refs-lead">Od menších týmů až po firmy, které řídí desítky projektů najednou.</p>
  <div class="refs-stage" aria-roledescription="karusel" aria-label="Reference zákazníků">{cards}</div>
  <div class="refs-arrows"><button type="button" class="r-prev" aria-label="Předchozí reference">‹</button><span class="refs-count" aria-live="polite">1 / {len(QUOTES)}</span><button type="button" class="r-next" aria-label="Další reference">›</button></div>
  <div class="refs-logos" aria-hidden="true">
    <div class="marquee"><div class="marquee-track">{row * 4}</div></div>
    <div class="marquee reverse"><div class="marquee-track">{row_rev * 4}</div></div>
  </div>
</section>'''

def _bar(name, w, d):
    return f'<div class="m-row m-pop" style="--d:{d}s"><span>{name}</span><em>{w} %</em><i class="m-bar"><b style="--w:{w}%"></b></i></div>'

def _chk(t, d, done=True):
    return f'<div class="m-chk m-pop{" done" if done else ""}" style="--d:{d}s"><span class="m-box">{CHECK_I if done else ""}</span>{t}</div>'

def _pill(t, ok=False):
    return f'<span class="m-pill{" ok" if ok else ""}">{t}</span>'

def _mini(title, pill, body, extra=""):
    return f'<div class="mini{extra}"><div class="m-head">{title} {pill}</div>{body}</div>'

SIG_PATH = '<svg viewBox="0 0 220 56" aria-hidden="true"><path d="M6 40c14-22 22-30 28-24s-10 26 0 26 18-30 26-28-2 22 8 22 14-18 22-18 4 14 14 14 16-12 30-14 40 4 74-2" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/></svg>'

M_SITES = _mini("Moje stavby", _pill("12 aktivních"),
    _bar("RD Klínovec", 72, .2) + _bar("Rezidence Park", 45, .35) + _bar("Hala Kladno", 90, .5))
M_NOTES = _mini("Dnes, 14:20", _pill("Koupelna"),
    _chk("Obklad stěn hotový", .2) + _chk("Silikon u vany", .4) + _chk("Zítra spárování", .6, False))
M_CREWS = _mini("Čety dnes", _pill("7 / 8 na místě", True),
    '<div class="m-crew m-pop" style="--d:.2s"><span class="m-avs"><i>JN</i><i>PK</i><i>TS</i><i>MV</i></span><b>Četa A</b><em>Okna, Brno</em></div>'
    '<div class="m-crew m-pop" style="--d:.4s"><span class="m-avs"><i>LH</i><i>OB</i><i>RD</i></span><b>Četa B</b><em>Fasáda, Zlín</em></div>')
M_SERVICE = _mini("Zakázka #1042", _pill("Hotovo", True),
    '<div class="m-line m-pop" style="--d:.2s"><span>Filtr kotle</span><em>1 ks</em></div>'
    '<div class="m-line m-pop" style="--d:.35s"><span>Těsnění</span><em>2 ks</em></div>'
    '<div class="m-line m-pop" style="--d:.5s"><span>Revizní zpráva</span><em>PDF</em></div>')
M_INVEST = _mini("Průběh stavby", _pill("64 % hotovo"),
    '<div class="m-chart">' + "".join(f'<i style="--h:{h}%;--d:{.1 + k * .08:.2f}s"></i>' for k, h in enumerate([22, 34, 30, 48, 56, 52, 70, 82])) + '</div>')
M_DOZOR = _mini("Kontrolní den", _pill("12. 11."),
    _chk("Výztuž stropu", .2) + _chk("Hydroizolace", .35)
    + f'<div class="m-sig m-pop" style="--d:.5s">{SIG_PATH}{_pill("Podepsáno", True)}</div>')

AUDIENCE = [
    ("Stavební firmy", "Desítky staveb, jeden přehled. Deníky, vícepráce i lidé pod kontrolou.", ["Stavební deník", "Vícepráce", "Timeline"], "c-white", M_SITES),
    ("Řemeslníci a živnostníci", "Deník v telefonu za pár minut denně, bez papírů v autě.", ["Zápis z mobilu", "Fotky s GPS", "Podpis"], "c-yellow", M_NOTES),
    ("Montážní firmy", "Montážní deník pro každou četu a okamžitý přehled o hotové práci.", ["Montážní deník", "Pracovní skupiny", "Docházka"], "c-dark", M_CREWS),
    ("Servisní firmy", "Historie každé zakázky, použitý materiál i kontroly na jednom místě.", ["Servisní deník", "Materiál", "Dokumenty"], "c-soft", M_SERVICE),
    ("Developeři a investoři", "Vidíte průběh stavby online, bez telefonátů a čekání na reporty.", ["Přístup pro investora", "Statistiky", "Export PDF"], "c-white", M_INVEST),
    ("Technický dozor", "Kontrolní dny a podpisy přímo v deníku, s platností podle zákona.", ["Kvalifikovaný podpis", "Upozornění", "Archiv"], "c-yellow", M_DOZOR),
]

def audience():
    cards = "".join(f'''<article class="aud {cls}">
      <div class="aud-media" aria-hidden="true">{ui}</div>
      <h3>{t}</h3><p>{d}</p>
      <ul>{"".join(f"<li>{c}</li>" for c in chips)}</ul>
    </article>''' for t, d, chips, cls, ui in AUDIENCE)
    return f'''<section class="who" aria-labelledby="who-title">
  <div class="who-sticky">
    <div class="who-head"><h2 class="h-section" id="who-title">Pro koho je BULDO</h2><p>Od jednoho řemeslníka po firmu se stovkou lidí.</p><div class="who-progress" aria-hidden="true"><i></i></div></div>
    <div class="who-viewport"><div class="who-track">{cards}</div></div>
  </div>
</section>'''
