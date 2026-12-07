"""Genera le pagine del sito: index.html, menu.html, privacy.html (italiano), en/… (inglese) e 404.html.
Lo stile (style.css) viene incorporato nelle pagine per non bloccare il primo caricamento.
Nessun prezzo nel sito, per scelta del cliente."""
import html, re, os, datetime
from menu_data import *

SITE = "https://www.ristorantedegliorti.it/"
TEL = "+39075812549"
EMAIL = "info@ristorantedegliortiassisi.com"
MAPS = "https://www.google.com/maps/dir/?api=1&amp;destination=Ristorante+degli+Orti%2C+Salita+degli+Orti+8%2C+06081+Assisi+PG"
CSS = open("style.css", encoding="utf-8").read()
YEAR = datetime.date.today().year
TODAY = datetime.date.today().isoformat()

# Pagina in costruzione: lingua iniziale e prefisso per i file (img/, fonts/, script.js).
# P = "" per le pagine italiane, "../" per quelle in en/, "/" per la 404 (che può comparire a qualsiasi profondità).
CUR = {"lang": "it", "P": "", "abs": False}

def e(s): return html.escape(s, quote=True)
def t(it, en, tag="span"):
    if it == en: return e(it)
    return f'<{tag} class="it">{e(it)}</{tag}><{tag} class="en" lang="en">{e(en)}</{tag}>'
def P(): return CUR["P"]
def U(page, anchor=""):
    """Indirizzo di una pagina nella stessa lingua: index, menu, privacy."""
    if CUR["abs"]: base = "/" if page == "index" else f"/{page}.html"
    else: base = "./" if page == "index" else f"{page}.html"
    return base + anchor
def TELTXT(): return t("075 812549", "+39 075 812549")

LEAF = '<svg class="vg" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 19c0-8 5-14 15-15-1 10-7 15-15 15Z"/></svg>'
PHONE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1Z"/></svg>'
BOOK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 3h14v18H5Zm3 4v2h8V7Zm0 4v2h8v-2Zm0 4v2h5v-2Z"/></svg>'
PIN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7Zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5Z"/></svg>'

# ---------------- menu ----------------
def allergens(al):
    if not al: return ""
    nums = [int(x) for x in al.split("-")]
    it = ", ".join(ALLERGENI_BREVI[n][0] for n in nums)
    en = ", ".join(ALLERGENI_BREVI[n][1] for n in nums)
    return f'<p class="al"><span class="alab">{t("Allergeni", "Allergens")}</span> {t(it, en)}</p>'

def dish(d, cls=""):
    it, en, dit, den, al, veg, nota = d
    star = f'<sup class="st" aria-label="{"prodotto congelato" if nota == "*" else "prodotto abbattuto in loco"}">{nota}</sup>' if nota else ""
    meta = f'{LEAF}<span class="sr">{t("vegetariano", "vegetarian")}</span>' if veg else ""
    desc = f'<p class="ds">{t(dit, den)}</p>' if dit else ""
    c = "dish" + (" veg" if veg else "") + (" " + cls if cls else "")
    name = t(it, en) if it == en else f'<span class="it">{e(it)}</span><span class="en" lang="en">{e(en)}<span class="itn" lang="it">{e(it)}</span></span>'
    return f'<li class="{c}"><div class="dn"><span class="nm">{name}{star}</span><span class="meta">{meta}</span></div>{desc}{allergens(al)}</li>'

def fig(slug, alt, eager=False):
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    p = P()
    return (f'<figure class="mfig"><img src="{p}img/{slug}-1000.webp" srcset="{p}img/{slug}-400.webp 400w, {p}img/{slug}-600.webp 600w, {p}img/{slug}-1000.webp 1000w" '
            f'sizes="(max-width:860px) 92vw, 540px" width="1000" height="667" {load} alt="{e(alt)}"></figure>')

def section(sid, it, en, items, food=True, extra="", after=""):
    return (f'<section class="msec{" food" if food else ""}" id="{sid}" aria-labelledby="h-{sid}"><h2 id="h-{sid}">{t(it, en)}</h2>'
            f'{extra}<ul class="dl">{"".join(dish(d) for d in items)}</ul>{after}</section>')

def wines(lst):
    out = []
    for n, c, it, en, glass in lst:
        g = '<sup class="st" title="Anche al bicchiere / Also by the glass">*</sup>' if glass else ""
        u = f'<p class="ds">{e(c)}{" · " + t(it, en) if it else ""}</p>'
        out.append(f'<li class="dish"><div class="dn"><span class="nm">{e(n)}{g}</span><span class="meta"></span></div>{u}</li>')
    return "".join(out)

def menu_html():
    a = section("antipasti", "Antipasti", "Starters", ANTIPASTI,
        extra=fig("tagliere-degli-orti", "Tagliere di salumi e formaggi umbri con torta al testo, bruschette e confettura", eager=True))
    p = section("primi", "Primi piatti", "Pasta & soups", PRIMI,
        extra=fig("strangozzi-al-tartufo", "Un piatto di strangozzi al tartufo"))
    s = section("secondi", "Secondi piatti", "Main courses", SECONDI,
        extra=fig("maialino-al-forno", "Fette di maialino al forno con insalata"))
    c = section("contorni", "Contorni", "Side dishes", CONTORNI)
    ins = section("insalate", "Insalate grandi", "Large salads", INSALATE)
    o = f'<li class="or">{t("oppure", "or")}</li>'
    tr = f'''<section class="msec food trad" id="tradizione" aria-labelledby="h-tradizione">
<h2 id="h-tradizione">{t("Menù della tradizione", "Traditional set menu")}</h2>
<h3>{t("Primo, a scelta", "First course, choose one")}</h3><ul class="dl">{dish(PRIMI[0])}{o}{dish(("Foglie d’ulivo al pesto umbro d’erbette", "Olive-leaf-shaped pasta with Umbrian herb pesto", "", "", "1-8", True, ""))}</ul>
<h3>{t("Secondo, a scelta", "Main course, choose one")}</h3><ul class="dl">{dish(("Salsiccia umbra e insalata mista", "Umbrian sausage with mixed salad", "", "", "", False, ""))}{o}{dish(("Strapazzata di uova alle verdure e insalata mista", "Scrambled eggs with vegetables and mixed salad", "", "", "3", True, ""))}</ul>
<h3>{t("Dolce", "Dessert")}</h3><ul class="dl">{dish(("Sorbetto al limone", "Lemon sorbet", "", "", "1-3-7", False, ""), "keep")}</ul>
<p class="incl">{t("Acqua, un quarto di vino della casa a persona, caffè e coperto inclusi. Non cumulabile con Assisi Card o altre convenzioni.", "Water, a quarter litre of house wine per person, coffee and cover charge included. Cannot be combined with the Assisi Card or other offers.")}</p>
</section>'''
    d = section("dolci", "Dolci fatti in casa", "Homemade desserts", DOLCI, food=False,
        extra=fig("cheesecake-frutti-di-bosco", "Cheesecake ai frutti di bosco nel bicchiere, con crumble"))
    v = f'''<section class="msec" id="vini" aria-labelledby="h-vini"><h2 id="h-vini">{t("Vini dell’Umbria", "Umbrian wines")}</h2>
<p class="note">{t("Da Assisi, Bettona e Montefalco. Con l’asterisco, i vini serviti anche al bicchiere.", "From Assisi, Bettona and Montefalco. An asterisk marks wines also served by the glass.")}</p>
<h3>{t("Bianchi", "White")}</h3><ul class="dl">{wines(BIANCHI)}</ul>
<h3>{t("Rossi", "Red")}</h3><ul class="dl">{wines(ROSSI)}</ul>
<p class="incl">{t("Vino della casa sfuso, Cantine di Bettona: bianco Grechetto e rosso Sangiovese, in caraffa da un quarto, mezzo litro e un litro.", "House wine from Cantine di Bettona: white Grechetto and red Sangiovese, in quarter, half and one-litre carafes.")}</p></section>'''
    caffe = "".join(dish((x, y, z, w, "", False, "")) for x, y, z, w in CAFFE)
    b = section("bevande", "Bevande e caffè", "Drinks and coffee", BEVANDE, food=False,
        after=f'<h3>{t("Caffè e dopo cena", "Coffee and digestifs")}</h3><ul class="dl cols">{caffe}</ul>')
    # due colonne bilanciate a computer; su telefono l'ordine è quello del menu
    return (f'<div class="cols2"><div>{a}{p}{ins}</div><div>{s}{c}{tr}{d}</div></div>'
            f'<div class="cols2"><div>{v}</div><div>{b}</div></div>')

VEG = sum(1 for L in (ANTIPASTI, PRIMI, SECONDI, CONTORNI, INSALATE) for d in L if d[5])

# ---------------- parti comuni ----------------
PATHS = {"index": "", "menu": "menu.html", "privacy": "privacy.html"}

def head(page, title, desc, extra="", index=True):
    it_t, en_t = title; it_d, en_d = desc
    lang = CUR["lang"]
    p = P()
    path = PATHS.get(page, "")
    canon = SITE + ("en/" if lang == "en" else "") + path
    alt = ""
    if page in PATHS:
        alt = (f'<link rel="alternate" hreflang="it" href="{SITE}{path}">'
               f'<link rel="alternate" hreflang="en" href="{SITE}en/{path}">'
               f'<link rel="alternate" hreflang="x-default" href="{SITE}{path}">\n')
    tt, dd = (en_t, en_d) if lang == "en" else (it_t, it_d)
    css = CSS.replace("url(fonts/", f"url({p}fonts/")
    robots = '' if index else '<meta name="robots" content="noindex">\n'
    return f'''<!DOCTYPE html>
<html lang="{lang}" data-lang="{lang}" data-title-it="{e(it_t)}" data-title-en="{e(en_t)}"{' data-inpage="1"' if page not in PATHS else ''}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(tt)}</title>
<meta name="description" content="{e(dd)}">
{robots}{f'<link rel="canonical" href="{canon}">' if page in PATHS else ''}
{alt}<meta property="og:type" content="website"><meta property="og:site_name" content="Ristorante degli Orti">
<meta property="og:title" content="{e(tt)}"><meta property="og:description" content="{e(dd)}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{SITE}img/og-ristorante-degli-orti.jpg">
<meta property="og:locale" content="{"en_GB" if lang == "en" else "it_IT"}"><meta property="og:locale:alternate" content="{"it_IT" if lang == "en" else "en_GB"}">
<meta name="theme-color" content="#f7f2e8" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#141c17" media="(prefers-color-scheme: dark)">
<link rel="icon" href="{p}img/icon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="{p}img/icon-180.png">
<link rel="preload" href="{p}fonts/imfell-dp-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{p}fonts/abhaya-400.woff2" as="font" type="font/woff2" crossorigin>
{extra}<style>{css}</style>
</head>
<body>'''

def langswitch(page):
    lang = CUR["lang"]
    key = "index" if page == "home" else page
    if key not in PATHS:  # 404: cambio lingua nella pagina stessa
        return ('<div class="lang" role="group" aria-label="Lingua / Language">'
                '<button type="button" data-l="it" aria-pressed="true" lang="it" title="Italiano">IT</button>'
                '<button type="button" data-l="en" aria-pressed="false" lang="en" title="English">EN</button></div>')
    path = PATHS[key]
    if lang == "it": it_href, en_href = (path or "./"), "en/" + path
    else: it_href, en_href = "../" + path, (path or "./")
    cur = lambda l: ' aria-current="true"' if l == lang else ""
    return (f'<nav class="lang" aria-label="Lingua / Language">'
            f'<a data-l="it" href="{it_href}" hreflang="it" lang="it" title="Italiano"{cur("it")}>IT</a>'
            f'<a data-l="en" href="{en_href}" hreflang="en" lang="en" title="English"{cur("en")}>EN</a></nav>')

def header(page):
    cur = lambda p: ' aria-current="page"' if p == page else ""
    home_anchor = "#ristorante" if page == "home" else U("index", "#ristorante")
    hours = "#orari" if page == "home" else U("index", "#orari")
    p = P()
    return f'''<a class="sr skip" href="#main">{t("Vai al contenuto", "Skip to content")}</a>
<header class="top"><div class="wrap">
 <a class="logo" href="{U("index")}" aria-label="Ristorante degli Orti, pagina iniziale"><img class="lv" src="{p}img/logo-verde-260.webp" alt="Ristorante degli Orti" width="260" height="108"><img class="lc" src="{p}img/logo-crema-260.webp" alt="" width="260" height="108"></a>
 <nav class="main" aria-label="Principale">
  <a href="{home_anchor}">{t("Il ristorante", "The restaurant")}</a><a href="{U("menu")}"{cur("menu")}>Menu</a><a href="{hours}">{t("Orari e indirizzo", "Hours & address")}</a>
 </nav>
 {langswitch(page)}
 <a class="btn pri call" href="tel:{TEL}" title="Chiama per prenotare">{PHONE}{TELTXT()}</a>
</div></header>'''

def footer(page):
    hours = "#orari" if page == "home" else U("index", "#orari")
    p = P()
    return f'''<footer><div class="wrap">
 <div><img src="{p}img/logo-crema-260.webp" alt="Ristorante degli Orti, Assisi" width="260" height="108" loading="lazy"></div>
 <div><p>Salita degli Orti 8, 06081 Assisi (PG)</p><p><a href="tel:{TEL}">{TELTXT()}</a></p><p><a href="mailto:{EMAIL}">{EMAIL}</a></p><p><a href="{U("menu")}">Menu</a> · <a href="{hours}">{t("Orari e indirizzo", "Hours & address")}</a></p></div>
 <div><p><a href="https://www.instagram.com/ristorantedegliorti/">Instagram</a> · <a href="https://www.facebook.com/ristorantedegliortiassisi">Facebook</a></p></div>
</div>
<div class="wrap legal">© {YEAR} Ristorante degli Orti S.n.c. · {t("P.IVA", "VAT no.")} 03196490548 · <a href="{U("privacy")}">Privacy</a> · {t("Sito di", "Website by")} <a href="https://www.kleocomunicazione.it">Kleo Comunicazione</a></div>
</footer>
<nav class="abar" aria-label="{e("Azioni rapide")}">
 <a class="pri" href="tel:{TEL}">{PHONE}{t("Chiama", "Call")}</a>
 <a href="{U("menu")}"{' aria-current="page"' if page == "menu" else ""}>{BOOK}Menu</a>
 <a href="{hours}">{PIN}{t("Orari", "Hours")}</a>
</nav>
<script src="{p}script.js" defer></script>
</body>
</html>'''

def hours_list():
    return "".join(
        f'<li data-d="{d}"{" class=\"cl\"" if d == 3 else ""}><b>{t(i, en)}</b><span class="h">{t("chiuso", "closed") if d == 3 else "12:30–15:00 · 19:30–21:30"}</span></li>'
        for d, i, en in [(1, "Lunedì", "Monday"), (2, "Martedì", "Tuesday"), (3, "Mercoledì", "Wednesday"), (4, "Giovedì", "Thursday"),
                         (5, "Venerdì", "Friday"), (6, "Sabato", "Saturday"), (0, "Domenica", "Sunday")])

JSONLD = f'''<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"Restaurant","name":"Ristorante degli Orti","url":"{SITE}","image":"{SITE}img/og-ristorante-degli-orti.jpg","logo":"{SITE}img/icon-512.png",
"telephone":"+39 075 812549","email":"{EMAIL}",
"address":{{"@type":"PostalAddress","streetAddress":"Salita degli Orti 8","addressLocality":"Assisi","postalCode":"06081","addressRegion":"PG","addressCountry":"IT"}},
"servesCuisine":["Cucina umbra","Italiana"],"foundingDate":"1985","acceptsReservations":"True","hasMenu":"{SITE}menu.html",
"openingHoursSpecification":[{{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Thursday","Friday","Saturday","Sunday"],"opens":"12:30","closes":"15:00"}},
{{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Thursday","Friday","Saturday","Sunday"],"opens":"19:30","closes":"21:30"}}],
"sameAs":["https://www.instagram.com/ristorantedegliorti/","https://www.facebook.com/ristorantedegliortiassisi"],"geo":{{"@type":"GeoCoordinates","latitude":43.069447,"longitude":12.6175}}}}
</script>
'''

def dfig(slug, it, en, sit, sen, anchor, alt, big=False):
    p = P()
    src = f'{p}img/{slug}-1000.webp" srcset="{p}img/{slug}-400.webp 400w, {p}img/{slug}-600.webp 600w, {p}img/{slug}-1000.webp 1000w'
    return (f'<figure{" class=\"big\"" if big else ""}><a href="{U("menu", "#" + anchor)}"><img src="{src}" sizes="{"(max-width:820px) 92vw, 460px" if big else "(max-width:820px) 46vw, 330px"}" width="1000" height="667" loading="lazy" alt="{e(alt)}">'
            f'<figcaption><span class="hand">{t(it, en)}</span><small>{t(sit, sen)}</small></figcaption></a></figure>')

EN_ATTR = {
 "Cheesecake ai frutti di bosco nel bicchiere": "Wild berry cheesecake served in a glass",
 "Cheesecake ai frutti di bosco nel bicchiere, con crumble": "Wild berry cheesecake served in a glass, with crumble",
 "Fette di maialino al forno con insalata": "Slices of roast suckling pig with salad",
 "La sala principale con gli archi bianchi, il muro in pietra e i tavoli di legno": "The main dining room with white arches, a stone wall and wooden tables",
 "L’insegna di legno del Ristorante degli Orti nel vicolo di pietra, con un vaso di piante": "The wooden sign of Ristorante degli Orti in the stone lane, with a potted plant",
 "L’insegna in vetro colorato appesa all’esterno": "The stained-glass sign hanging outside",
 "Maialino al forno con insalata": "Roast suckling pig with salad",
 "Strangozzi al tartufo": "Strangozzi with truffle",
 "Tagliere di salumi e formaggi umbri con torta al testo": "Sharing board of Umbrian cured meats and cheeses with torta al testo",
 "Tagliere di salumi e formaggi umbri con torta al testo, bruschette e confettura": "Sharing board of Umbrian cured meats and cheeses with torta al testo, bruschetta and jam",
 "Un piatto di strangozzi al tartufo": "A plate of strangozzi with truffle",
 "Un tavolo apparecchiato e la lampada accesa in un angolo della sala": "A laid table and a lit lamp in a corner of the dining room",
 "Azioni rapide": "Quick actions", "Orari di apertura": "Opening hours", "Principale": "Main",
 "Qualche parola del menu": "Menu glossary", "Ristorante degli Orti, pagina iniziale": "Ristorante degli Orti, home page",
 "Sezioni del menu": "Menu sections", "prodotto abbattuto in loco": "blast-frozen on the premises",
 "prodotto congelato": "frozen product", "Chiama per prenotare": "Call to book",
 "Vai al contenuto": "Skip to content",
}
def en_attrs(doc, lang):
    """alt, aria-label e title: valore nella lingua della pagina + data-it-… e data-en-… per il cambio lingua."""
    def rep(m):
        attr, val = m.group(1), m.group(2)
        en = EN_ATTR.get(html.unescape(val))
        if not en: return m.group(0)
        shown = e(en) if lang == "en" else val
        return f'{attr}="{shown}" data-it-{attr}="{val}" data-en-{attr}="{e(en)}"'
    return re.sub(r'\b(alt|aria-label|title)="([^"]+)"', rep, doc)

# ---------------- home ----------------
def home_page():
    p = P()
    return head("index",
            ("Ristorante degli Orti · Cucina umbra nel centro di Assisi", "Ristorante degli Orti · Umbrian restaurant in Assisi’s old town"),
            ("Ristorante in Salita degli Orti, nel centro storico di Assisi, dal 1985: strangozzi, taglieri con torta al testo, secondi al forno, piatti vegetariani e vini umbri. Prenotazioni: 075 812549.",
             "Family-run restaurant on Salita degli Orti, in Assisi’s old town, since 1985: strangozzi pasta, sharing boards with torta al testo, oven-roasted mains, vegetarian dishes and Umbrian wines. Bookings: +39 075 812549."),
            JSONLD + f'<link rel="preload" as="image" href="{p}img/vicolo-insegna-1080.webp" imagesrcset="{p}img/vicolo-insegna-800.webp 800w, {p}img/vicolo-insegna-1080.webp 1080w, {p}img/vicolo-insegna-1920.webp 1920w" imagesizes="100vw" fetchpriority="high">\n'
            ) + header("home") + f'''
<main id="main">
<img class="hero-img" src="{p}img/vicolo-insegna-1080.webp" srcset="{p}img/vicolo-insegna-800.webp 800w, {p}img/vicolo-insegna-1080.webp 1080w, {p}img/vicolo-insegna-1920.webp 1920w" sizes="100vw" width="1920" height="960" fetchpriority="high" alt="L’insegna di legno del Ristorante degli Orti nel vicolo di pietra, con un vaso di piante">
<div class="intro"><div class="wrap">
 <div>
  <h1>{t("Di\u00a0madre\u00a0in\u00a0figlia, dal\u00a01985.", "From\u00a0mother\u00a0to\u00a0daughter, since\u00a01985.")}</h1>
  <p class="lead">{t("Strangozzi, taglieri con la torta al testo, secondi al forno e al coccio, vini dell’Umbria. Siamo in Salita degli Orti, un vicolo pedonale del centro storico di Assisi, a 50 metri da Piazza Santa Chiara.", "Strangozzi pasta, sharing boards with torta al testo flatbread, oven-roasted and clay-pot mains, and Umbrian wines. We’re on Salita degli Orti, a pedestrian lane in Assisi’s old town, 50 metres from Piazza Santa Chiara.")}</p>
 </div>
 <div class="card">
  <p class="today" id="status" aria-live="polite"><i></i><span id="stxt">{t("Pranzo e cena, chiuso il mercoledì", "Lunch and dinner, closed on Wednesdays")}</span></p>
  <p class="muted">{t("Pranzo", "Lunch")} 12:30–15:00 · {t("cena", "dinner")} 19:30–21:30<br>Salita degli Orti 8, Assisi</p>
  <a class="btn pri" href="tel:{TEL}">{PHONE}{t("Prenota: 075 812549", "Call to book: +39 075 812549")}</a>
  <p class="mail">{t("Oppure scrivete a", "Or write to")} <a href="mailto:{EMAIL}">{EMAIL}</a></p>
  <a class="more" href="{U("menu")}">{t("Leggi il menu", "See the menu")}</a>
 </div>
</div></div>

<section class="house" id="ristorante" aria-labelledby="h-rist"><div class="wrap">
 <div>
  <h2 id="h-rist">{t("Il ristorante", "The restaurant")}</h2>
  <p class="lead">{t("Dal 1985, il Ristorante degli Orti racconta una storia tutta al femminile. Tutto è iniziato dalla passione di Elena e Maria, due sorelle unite dal desiderio di condividere i piatti semplici e genuini della loro famiglia. Oggi la tradizione prosegue grazie alle figlie e alle nipoti, che guidano la cucina e la sala affiancate da uno staff che, negli anni, è diventato una vera famiglia.", "Since 1985, Ristorante degli Orti has been a story of women. It all began with Elena and Maria, two sisters who wanted to share the simple, honest dishes of their family. Today their daughters and granddaughters carry the tradition on, running the kitchen and the dining room with a staff that, over the years, has become a family too.")}</p>
  <p class="lead">{t("Si arriva a piedi, salendo il vicolo tra muri di pietra e vasi di piante fino all’insegna di legno. Dentro ci sono archi bianchi, pareti verdi, un muro in pietra a vista e tavoli apparecchiati con le tovagliette a quadri. Con il bel tempo si mangia anche fuori, nella piazzetta davanti al ristorante.", "You walk up the lane, between stone walls and potted plants, to the wooden sign. Inside there are white arches, green walls, an exposed stone wall and tables laid with checked placemats. When the weather is fine, there are also tables outside in the small square in front.")}</p>
  <p class="lead">{t("La cucina è quella umbra: strangozzi, salumi e formaggi della regione, torta al testo, l’olio di Assisi e il tartufo scorzone. I vini vengono da cantine di Assisi, Bettona e Montefalco.", "The cooking is Umbrian: strangozzi, local cured meats and cheeses, torta al testo, Assisi olive oil and scorzone truffle. The wines are from Assisi, Bettona and Montefalco.")}</p>
  <p class="lead">{t(f"Chi non mangia carne ha scelta dagli antipasti ai secondi: nel menu i {VEG} piatti vegetariani sono segnati con una foglia.", f"If you don’t eat meat, there are options from starters to mains: the {VEG} vegetarian dishes are marked with a leaf on the menu.")}</p>
  <p class="lead reviews">{t("Cosa ne pensano i nostri ospiti: leggete le recensioni su ", "What our guests think: read the reviews on ")}<a href="https://www.tripadvisor.it/Restaurant_Review-g187905-d1576167-Reviews-Ristorante_Degli_Orti_Assisi-Assisi_Province_of_Perugia_Umbria.html">Tripadvisor</a>{t(" e su ", " and on ")}<a href="https://www.google.com/maps/search/?api=1&amp;query=Ristorante+degli+Orti+Salita+degli+Orti+8+Assisi">Google</a>.</p>
 </div>
 <div class="photos">
  <figure class="wide"><img src="{p}img/sala-1400.webp" srcset="{p}img/sala-800.webp 800w, {p}img/sala-1400.webp 1400w" sizes="(max-width:820px) 92vw, 560px" width="1400" height="700" loading="lazy" alt="La sala principale con gli archi bianchi, il muro in pietra e i tavoli di legno"></figure>
  <figure><img src="{p}img/insegna-vetrata-800.webp" srcset="{p}img/insegna-vetrata-360.webp 360w, {p}img/insegna-vetrata-500.webp 500w, {p}img/insegna-vetrata-800.webp 800w" sizes="(max-width:820px) 46vw, 275px" width="800" height="1000" loading="lazy" alt="L’insegna in vetro colorato appesa all’esterno"></figure>
  <figure><img src="{p}img/sala-angolo-800.webp" srcset="{p}img/sala-angolo-360.webp 360w, {p}img/sala-angolo-500.webp 500w, {p}img/sala-angolo-800.webp 800w" sizes="(max-width:820px) 46vw, 275px" width="800" height="1000" loading="lazy" alt="Un tavolo apparecchiato e la lampada accesa in un angolo della sala"></figure>
 </div>
</div></section>

<section class="dishes-sec" id="cucina" aria-labelledby="h-cucina"><div class="wrap">
 <div class="dhead"><h2 id="h-cucina">{t("Dal menu", "From the menu")}</h2><a class="more" href="{U("menu")}">{t("Il menu completo", "See the full menu")}</a></div>
 <div class="dishes">
  {dfig("tagliere-degli-orti", "Tagliere degli Orti", "Degli Orti sharing board", "Salumi e formaggi umbri, bruschette, torta al testo", "Umbrian cured meats and cheeses, bruschetta, torta al testo", "antipasti", "Tagliere di salumi e formaggi umbri con torta al testo", big=True)}
  {dfig("strangozzi-al-tartufo", "Strangozzi al tartufo", "Strangozzi with truffle", "Con tartufo scorzone di Assisi", "With Assisi scorzone truffle", "primi", "Strangozzi al tartufo")}
  {dfig("maialino-al-forno", "Maialino al forno", "Roast suckling pig", "Arrotolato e cotto al forno", "Rolled and oven-roasted", "secondi", "Maialino al forno con insalata")}
  {dfig("cheesecake-frutti-di-bosco", "Cheesecake", "Cheesecake", "Ai frutti di bosco, fatta in casa", "Homemade, with wild berries", "dolci", "Cheesecake ai frutti di bosco nel bicchiere")}
 </div>
 <p class="trad-note">{t("C’è anche il Menù della tradizione: strangozzi alla norcina o foglie d’ulivo al pesto d’erbette, poi salsiccia umbra o strapazzata di uova alle verdure, e sorbetto al limone. Acqua, un quarto di vino della casa, caffè e coperto sono inclusi.", "There’s also a traditional set menu: strangozzi Norcia-style or olive-leaf pasta with herb pesto, followed by Umbrian sausage or scrambled eggs with vegetables, and a lemon sorbet to finish. Water, a quarter litre of house wine, coffee and cover charge are included.")}</p>
 <p class="gl-link"><a class="more" href="{U("menu", "#parole")}">{t("Strangozzi, torta al testo, scorzone: cosa sono", "Strangozzi, torta al testo, scorzone: what they are")}</a></p>
</div></section>

<section class="visit" id="orari" aria-labelledby="h-orari"><div class="wrap">
 <h2 id="h-orari">{t("Orari e indirizzo", "Hours & address")}</h2>
 <div class="grid">
  <div>
   <ul class="hours" id="hours" aria-label="{e("Orari di apertura")}">{hours_list()}</ul>
   <p class="hnote" id="closure-note">{t("Nei giorni festivi gli orari possono cambiare: nel dubbio, chiamate prima di venire.", "Hours may change on public holidays: if in doubt, call before you come.")}</p>
   <div class="groups"><h3>{t("Gruppi e ricorrenze", "Groups and celebrations")}</h3><p>{t("Per tavolate, compleanni e pranzi di gruppo chiamateci: decidiamo insieme sala e menu.", "For large parties, birthdays and group lunches, give us a call and we’ll plan the room and the menu with you.")}</p></div>
  </div>
  <div>
   <address>Salita degli Orti 8<br>06081 Assisi (PG)</address>
   <p>{t("Il vicolo è nella zona pedonale, a 50 metri da Piazza Santa Chiara: l’ultimo tratto si fa a piedi.", "The lane is in the pedestrian zone, 50 metres from Piazza Santa Chiara, so the last stretch is on foot.")}</p>
   <h3 class="park-h">{t("Se arrivate in auto", "Coming by car")}</h3>
   <ul class="park">
    <li><b>{t("Parcheggio Mojano", "Mojano car park")}</b> — {t("coperto, aperto 24 ore; le scale mobili salgono verso Santa Chiara.", "covered, open 24 hours; escalators take you up towards Santa Chiara.")} <a href="https://www.google.com/maps/dir/?api=1&amp;destination=Parcheggio+Saba+Mojano+Assisi">{t("Indicazioni", "Directions")}</a></li>
    <li><b>{t("Parcheggio Porta Nuova", "Porta Nuova car park")}</b> — {t("all’ingresso sud-est del centro storico, aperto 24 ore; da Porta Nuova a Santa Chiara sono pochi minuti a piedi, in leggera salita.", "at the south-east entrance to the old town, open 24 hours; from Porta Nuova to Santa Chiara it’s a short walk, gently uphill.")} <a href="https://www.google.com/maps/dir/?api=1&amp;destination=Parcheggio+Porta+Nuova+Assisi">{t("Indicazioni", "Directions")}</a></li>
   </ul>
   <div class="row"><a class="btn pri" href="{MAPS}">{PIN}{t("Indicazioni per il ristorante", "Directions to the restaurant")}</a><button class="btn" type="button" id="loadmap">{t("Mostra la mappa", "Show the map")}</button></div>
   <p class="mapnote">{t("La mappa è di Google e si carica solo se la aprite: da quel momento Google riceve alcuni dati tecnici, come spiegato nella ", "The map is provided by Google and only loads if you open it; Google then receives some technical data, as explained in our ")}<a href="{U("privacy")}">{t("pagina privacy", "privacy notice")}</a>.</p>
   <div id="map"></div>
   <div class="contacts" id="contatti">
    <p>{t("Prenotazioni", "Bookings")}: <a href="tel:{TEL}">{TELTXT()}</a></p>
    <p>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
   </div>
  </div>
 </div>
</div></section>
</main>
''' + footer("home")

# ---------------- menu ----------------
def menu_page():
    tabs = "".join(f'<a href="#{a}">{t(b, c)}</a>' for a, b, c in [
        ("antipasti", "Antipasti", "Starters"), ("primi", "Primi", "Pasta & soups"), ("secondi", "Secondi", "Mains"),
        ("contorni", "Contorni", "Sides"), ("tradizione", "Menù della tradizione", "Set menu"),
        ("dolci", "Dolci", "Desserts"), ("vini", "Vini", "Wines"), ("bevande", "Bevande", "Drinks")])
    gloss = "".join(f'<div><dt>{t(a, b)}</dt><dd>{t(c, d)}</dd></div>' for a, b, c, d in [
        ("Strangozzi", "Strangozzi", "pasta umbra lunga, a sezione quadrata", "long, square-cut Umbrian pasta"),
        ("Torta al testo", "Torta al testo", "pane basso umbro, cotto sulla piastra", "Umbrian flatbread cooked on a griddle, the testo"),
        ("Scorzone", "Scorzone", "tartufo nero estivo", "summer black truffle"),
        ("Al coccio", "Al coccio", "cotto in un tegame di terracotta", "cooked in a terracotta pot")])
    p = P()
    return head("menu",
            ("Menu · Ristorante degli Orti, Assisi", "Menu · Ristorante degli Orti, Assisi"),
            ("Il menu del Ristorante degli Orti ad Assisi: antipasti e taglieri umbri, strangozzi, secondi, piatti vegetariani, dolci fatti in casa e vini dell’Umbria.",
             "The menu at Ristorante degli Orti in Assisi: Umbrian starters and sharing boards, strangozzi pasta, mains, vegetarian dishes, homemade desserts and Umbrian wines, with allergens for every dish."),
            f'<link rel="preload" as="image" href="{p}img/tagliere-degli-orti-600.webp" imagesrcset="{p}img/tagliere-degli-orti-600.webp 600w, {p}img/tagliere-degli-orti-1000.webp 1000w" imagesizes="(max-width:860px) 92vw, 540px">\n'
            ) + header("menu") + f'''
<main id="main">
<div class="mtitle"><div class="wrap">
 <h1>Menu</h1>
 <p class="lead">{t(f"La foglia segna i {VEG} piatti vegetariani. Sotto ogni piatto trovate gli allergeni; dove la riga manca, il piatto non ne contiene. Il menu può cambiare con le stagioni.", f"The leaf marks the {VEG} vegetarian dishes. Allergens are listed under each dish; where there is no allergen line, the dish contains none. The menu may change with the seasons.")}</p>
 <button class="vtog" type="button" id="vtog" aria-pressed="false" aria-controls="menu">{LEAF}{t("Mostra solo i vegetariani", "Show vegetarian dishes only")}</button>
</div></div>
<nav class="tabs" aria-label="{e("Sezioni del menu")}"><div class="wrap">{tabs}</div></nav>
<div id="menu"><div class="wrap">
 {menu_html()}
 <div class="notes">
  <div>
   <p>{t("* Prodotto congelato all’origine. ** Prodotto fresco, abbattuto e congelato da noi.", "* Frozen at source. ** Prepared fresh, then blast-frozen on the premises.")}</p>
   <p>{t("Allergeni secondo il Regolamento UE 1169/2011. Per gli allergeni di bevande, vini e liquori chiedete al personale.", "Allergens as per EU Regulation 1169/2011. For allergens in drinks, wines and spirits, please ask our staff.")}</p>
   <p>{t("Se avete allergie o intolleranze, ditelo a chi vi serve.", "If you have any allergies or intolerances, please let your server know.")}</p>
  </div>
  <div><h2 class="gl-h" id="parole">{t("Qualche parola del menu", "A few menu words")}</h2><dl class="gloss">{gloss}</dl></div>
 </div>
</div></div>
<section class="book" aria-labelledby="h-book"><div class="wrap">
 <h2 id="h-book">{t("Prenota un tavolo", "Book a table")}</h2>
 <p>{t("Pranzo 12:30–15:00, cena 19:30–21:30, chiuso il mercoledì. Salita degli Orti 8, nel centro storico di Assisi.", "Lunch 12:30–15:00, dinner 19:30–21:30, closed on Wednesdays. Salita degli Orti 8, in Assisi’s old town.")}</p>
 <div class="row"><a class="btn pri" href="tel:{TEL}">{PHONE}{TELTXT()}</a><a class="btn" href="{MAPS}">{PIN}{t("Indicazioni stradali", "Get directions")}</a></div>
</div></section>
</main>
''' + footer("menu")

# ---------------- privacy ----------------
def privacy_page():
    def sec(h_it, h_en, it, en):
        return f'<h2>{t(h_it, h_en)}</h2>' + "".join(f'<p>{t(a, b)}</p>' for a, b in zip(it, en))
    body = (
      sec("Chi tratta i dati", "Who is responsible for your data",
          ["Ristorante degli Orti S.n.c., Salita degli Orti 8, 06081 Assisi (PG), P.IVA 03196490548. Per qualsiasi richiesta: " + EMAIL + "."],
          ["Ristorante degli Orti S.n.c., Salita degli Orti 8, 06081 Assisi (PG), Italy, VAT no. 03196490548. For any request: " + EMAIL + "."]) +
      sec("Navigazione del sito", "Browsing this website",
          ["Il sito è ospitato da GitHub Pages (GitHub, Inc.). Quando lo visitate, il servizio registra dati tecnici come indirizzo IP, browser e pagine richieste, per far funzionare il sito e proteggerlo da abusi.",
           "Il sito non usa strumenti di statistica, profilazione o pubblicità."],
          ["This website is hosted by GitHub Pages (GitHub, Inc.). When you visit it, the service records technical data such as your IP address, browser and the pages requested, to run the site and protect it from abuse.",
           "The site uses no analytics, profiling or advertising tools."]) +
      sec("Cookie e memoria del browser", "Cookies and browser storage",
          ["Il sito non imposta cookie. Salva nel vostro browser solo la lingua che scegliete, per mostrarvela alla visita successiva: potete cancellarla dalle impostazioni del browser."],
          ["The site sets no cookies. It only stores the language you choose in your browser, so it can show it on your next visit; you can delete it in your browser settings."]) +
      sec("Mappa di Google", "Google map",
          ["La mappa nella pagina iniziale si carica solo se premete «Mostra la mappa». Da quel momento Google (Google Ireland Ltd.) riceve dati come il vostro indirizzo IP e può usare cookie, secondo la propria informativa: policies.google.com/privacy."],
          ["The map on the home page only loads if you press “Show the map”. From then on Google (Google Ireland Ltd.) receives data such as your IP address and may use cookies, under its own privacy policy: policies.google.com/privacy."]) +
      sec("Prenotazioni e richieste", "Bookings and enquiries",
          ["Se ci chiamate o ci scrivete, usiamo i dati che ci comunicate (nome, recapiti, data e numero di persone) solo per rispondervi e gestire la prenotazione, e li conserviamo per il tempo necessario a farlo."],
          ["If you call or write to us, we use the details you give us (name, contact details, date and number of guests) only to reply and manage your booking, and keep them only as long as needed for that."]) +
      sec("Link ad altri siti", "Links to other websites",
          ["I link a Instagram, Facebook, Tripadvisor e Google Maps portano a siti con proprie informative sulla privacy."],
          ["Links to Instagram, Facebook, Tripadvisor and Google Maps lead to sites with their own privacy policies."]) +
      sec("Trasferimenti fuori dall’Unione europea", "Transfers outside the European Union",
          ["GitHub e Google possono trattare dati anche negli Stati Uniti, con le garanzie previste dal Regolamento UE 2016/679 (GDPR)."],
          ["GitHub and Google may also process data in the United States, with the safeguards required by EU Regulation 2016/679 (GDPR)."]) +
      sec("I vostri diritti", "Your rights",
          ["Potete chiederci in ogni momento di accedere ai vostri dati, correggerli, cancellarli, limitarne l’uso od opporvi, scrivendo a " + EMAIL + ". Potete anche presentare reclamo al Garante per la protezione dei dati personali (garanteprivacy.it)."],
          ["You can ask us at any time to access, correct or delete your data, restrict its use or object to it, by writing to " + EMAIL + ". You can also lodge a complaint with the Italian Data Protection Authority (garanteprivacy.it)."])
    )
    return head("privacy",
            ("Privacy · Ristorante degli Orti, Assisi", "Privacy notice · Ristorante degli Orti, Assisi"),
            ("Informativa sulla privacy del sito del Ristorante degli Orti, Assisi.", "Privacy notice for the Ristorante degli Orti website, Assisi.")
            ) + header("privacy") + f'''
<main id="main" class="legalpage"><div class="wrap narrow">
<h1>{t("Informativa sulla privacy", "Privacy notice")}</h1>
<p class="muted">{t("Ultimo aggiornamento: 7 dicembre 2026", "Last updated: 7 December 2026")}</p>
{body}
</div></main>
''' + footer("privacy")

# ---------------- 404 ----------------
def notfound_page():
    return head("404",
            ("Pagina non trovata · Ristorante degli Orti", "Page not found · Ristorante degli Orti"),
            ("Pagina non trovata.", "Page not found."), index=False
            ) + header("404") + f'''
<main id="main" class="legalpage"><div class="wrap narrow">
<h1>{t("Questa pagina non esiste", "This page doesn’t exist")}</h1>
<p class="lead">{t("L’indirizzo potrebbe essere sbagliato o non più attivo. Da qui potete tornare al sito o chiamarci.", "The address may be wrong or no longer in use. From here you can go back to the site or give us a call.")}</p>
<div class="row"><a class="btn pri" href="tel:{TEL}">{PHONE}{TELTXT()}</a><a class="btn" href="/">{t("Pagina iniziale", "Home page")}</a><a class="btn" href="/menu.html">Menu</a></div>
</div></main>
''' + footer("404")

# ---------------- scrittura ----------------
out = {}
for lang, prefix, folder in (("it", "", ""), ("en", "../", "en/")):
    CUR.update(lang=lang, P=prefix, abs=False)
    out[folder + "index.html"] = en_attrs(home_page(), lang)
    out[folder + "menu.html"] = en_attrs(menu_page(), lang)
    out[folder + "privacy.html"] = en_attrs(privacy_page(), lang)
CUR.update(lang="it", P="/", abs=True)
out["404.html"] = en_attrs(notfound_page(), "it")

os.makedirs("en", exist_ok=True)
for name, doc in out.items():
    open(name, "w", encoding="utf-8").write(doc)
    print(name, len(doc))

urls = ["", "menu.html", "en/", "en/menu.html"]
open("sitemap.xml", "w", encoding="utf-8").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    + "".join(
        f'  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod>'
        f'<xhtml:link rel="alternate" hreflang="it" href="{SITE}{u.replace("en/", "")}"/>'
        f'<xhtml:link rel="alternate" hreflang="en" href="{SITE}en/{u.replace("en/", "")}"/></url>\n' for u in urls)
    + '</urlset>\n')
print("vegetariani:", VEG)
