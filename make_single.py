"""Crea sito-completo.html: home e menu in un unico file autonomo (immagini, font e script inclusi).
La navigazione fra le due "pagine" avviene con gli indirizzi #menu, #antipasti, #orari ecc."""
import re, base64, os

def b64(path, mime): return f"data:{mime};base64," + base64.b64encode(open(path, "rb").read()).decode()
MIME = {".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg"}

home = open("index.html", encoding="utf-8").read()
menu = open("menu.html", encoding="utf-8").read()

head = home.split("<body>")[0]
header = re.search(r'<a class="sr skip".*?</header>', home, re.S).group(0)
main_home = re.search(r'<main id="main">(.*?)</main>', home, re.S).group(1)
main_menu = re.search(r'<main id="main">(.*?)</main>', menu, re.S).group(1)
tail = home.split("</main>")[1]  # footer + barra + script

body = (header
        + '\n<main id="main">\n<div class="view" data-view="home" id="home">' + main_home + '</div>\n'
        + '<div class="view" data-view="menu" hidden>' + main_menu + '</div>\n</main>' + tail)

# collegamenti interni: tutto diventa un indirizzo # nello stesso file
body = body.replace('href="menu.html#', 'href="#').replace('href="menu.html"', 'href="#menu"')
body = body.replace('href="./#', 'href="#').replace('href="./"', 'href="#home"')
body = body.replace('href="privacy.html"', 'href="https://www.ristorantedegliorti.it/privacy.html"')
body = body.replace(' aria-current="page"', '')

doc = head.replace("<html ", '<html data-single="1" ', 1) + "<body>" + body
doc = doc.replace("<title>Ristorante degli Orti · Cucina umbra nel centro di Assisi</title>",
                  "<title>Ristorante degli Orti · Assisi</title>")
doc = re.sub(r'\s(srcset|sizes|imagesrcset|imagesizes)="[^"]*"', "", doc)
doc = re.sub(r'<link rel="preload"[^>]*>\n?', "", doc)

def best(src):
    base = re.sub(r"-(600|800|500)\.webp$", "", src)
    for c in (base + "-1000.webp", base + "-1080.webp", base + "-800.webp", src):
        if os.path.exists(c): return c
    return src
doc = re.sub(r'src="(img/[^"]+)"', lambda m: 'src="' + b64(best(m.group(1)), MIME[os.path.splitext(best(m.group(1)))[1]]) + '"', doc)
doc = re.sub(r'href="(img/icon-[^"]+)"', lambda m: 'href="' + b64(m.group(1), "image/png") + '"', doc)
doc = re.sub(r"url\((fonts/[^)]+)\)", lambda m: "url(" + b64(m.group(1), "font/woff2") + ")", doc)

router = """
{
/* due viste nello stesso file: home e menu */
const MENU=['menu','antipasti','primi','secondi','contorni','insalate','tradizione','dolci','vini','bevande','parole'];
const views=[...document.querySelectorAll('.view')],menuLinks=[...document.querySelectorAll('a[href="#menu"]')];
let current='';
function route(){
  const id=decodeURIComponent(location.hash.slice(1));
  const v=MENU.includes(id)?'menu':'home';
  if(v!==current){views.forEach(x=>x.hidden=x.dataset.view!==v);current=v;
    document.title=v==='menu'?'Menu · Ristorante degli Orti, Assisi':'Ristorante degli Orti · Assisi';
    menuLinks.forEach(a=>v==='menu'?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));}
  const el=id&&id!=='menu'&&id!=='home'?document.getElementById(id):null;
  requestAnimationFrame(()=>{if(el)el.scrollIntoView();else window.scrollTo(0,0)});
}
addEventListener('hashchange',route);route();
}
"""
js = open("script.js", encoding="utf-8").read()
doc = doc.replace('<script src="script.js" defer></script>', "<script>" + js + router + "</script>")
assert 'href="./' not in doc and 'src="img/' not in doc and "url(fonts/" not in doc and "href=\"menu.html" not in doc 
open("sito-completo.html", "w", encoding="utf-8").write(doc)
print("sito-completo.html", round(len(doc) / 1024), "KB")
