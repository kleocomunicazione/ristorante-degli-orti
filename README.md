# Ristorante degli Orti · Assisi

Sito del Ristorante degli Orti, Salita degli Orti 8, Assisi. Realizzato da Kleo Comunicazione.
Statico, bilingue: pagine italiane alla radice (`index.html`, `menu.html`, `privacy.html`), inglesi in `en/`, più `404.html`. Senza dipendenze esterne.

- **Modificare testi o menu:** si cambiano `menu_data.py`, `build.py`, `style.css` o `script.js`, poi `python3 build.py` (rigenera tutte le pagine e la sitemap). Le note di progetto complete (`CLAUDE.md`) sono nell'archivio di Kleo e non vanno caricate qui: il repository è pubblico.
- **Il sito non contiene prezzi**, per scelta del cliente.

---

## Procedura: caricare il sito su GitHub

### 1. Creare il repository
1. Accedere a GitHub con l'account di Kleo.
2. In alto a destra **+** → **New repository**.
3. Nome: `ristorante-degli-orti`. Visibilità: **Public** (con l'account gratuito GitHub Pages funziona solo su repository pubblici).
4. Non spuntare "Add a README" (c'è già). **Create repository**.

### 2a. Caricare i file dal browser (il modo più semplice)
1. Nella pagina del repository vuoto, cliccare **uploading an existing file**.
2. Scompattare `ristorante-degli-orti-github.zip` sul computer e trascinare **il contenuto** della cartella `ristorante-degli-orti` (non la cartella stessa) nella pagina: `index.html` deve finire in cima al repository, non dentro una sottocartella.
3. I file che iniziano con il punto (`.gitignore`, `.nojekyll`, `.htaccess`) su Mac sono nascosti: in Finder premere **Cmd + Maiusc + .** per vederli e trascinarli. Non sono indispensabili per GitHub Pages, ma è meglio averli.
4. In fondo, messaggio "Prima versione del sito" → **Commit changes**.

### 2b. In alternativa, da terminale
```bash
cd ristorante-degli-orti
git init
git add .
git commit -m "Prima versione del sito"
git branch -M main
git remote add origin https://github.com/ACCOUNT-KLEO/ristorante-degli-orti.git
git push -u origin main
```
(sostituire `ACCOUNT-KLEO` con il nome dell'account o dell'organizzazione)

### 3. Pubblicare con GitHub Pages
1. Nel repository: **Settings** → nella barra laterale **Pages**.
2. In "Build and deployment" → Source: **Deploy from a branch**. Branch: **main**, cartella **/ (root)** → **Save**.
3. Dopo uno o due minuti il sito è online su `https://ACCOUNT-KLEO.github.io/ristorante-degli-orti/`.
4. Controllare: home, menu, cambio lingua, filtro vegetariani, mappa.

### 4. (Facoltativo) Collegare il dominio del ristorante
Solo quando il dominio è confermato.
1. **Settings → Pages → Custom domain**: scrivere `www.ristorantedegliorti.it` → **Save** (GitHub crea da solo il file `CNAME`).
2. Dal pannello DNS del dominio:
   - record **CNAME**: `www` → `ACCOUNT-KLEO.github.io`
   - record **A** per il dominio senza www: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
3. Attendere la propagazione (fino a 24 ore), poi spuntare **Enforce HTTPS**.
4. Se il dominio è diverso, aggiornare `SITE` in `build.py`, `robots.txt` e `sitemap.xml`, poi `python3 build.py` e ricaricare.

### 5. Aggiornamenti successivi
- Modificare i sorgenti, lanciare `python3 build.py`, ricaricare `index.html` e `menu.html` (dal browser: **Add file → Upload files**, sovrascrivono quelli esistenti).
- Oppure chiedere a Claude con GitHub collegato di fare modifica e commit.

### Se invece si resta su Hostinger
Caricare tutti i file nella cartella `public_html` (compreso `.htaccess`). I file `.py`, `.md`, `.gitignore` e `.nojekyll` non servono sul server e si possono omettere.
