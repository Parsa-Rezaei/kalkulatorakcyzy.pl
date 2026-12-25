import json, html, datetime

SITE = 'https://kalkulatorakcyzy.pl'
NAME = 'kalkulatorakcyzy.pl'
_d = datetime.date.today()
TODAY_ISO = _d.isoformat()                      # prawdziwa data zmiany (data budowy)
TODAY_PL = _d.strftime('%d.%m.%Y')
LEGAL = TODAY_PL                                # stan prawny sprawdzony w tym dniu
OWNER_NAME = 'Mohammad Parsa Rezaei'
OWNER_ADDR = 'ul. Politechniki 3B, pok. 717, 93-590 Łódź'
MAIL = 'parsa.rezaei.2014@gmail.com'
PHONE = '+48 579 139 744'
OMINIMO = 'https://www.awin1.com/cread.php?awinmid=131728&awinaffid=3171679&clickref=kalkulatorakcyzy'

CSP = "default-src 'none'; script-src 'self' https://static.cloudflareinsights.com https://aiweblifting.com; style-src 'self'; img-src 'self' data: https://partner.rankomat.pl https://aiweblifting.com; font-src 'self'; connect-src 'self' https://api.nbp.pl https://cloudflareinsights.com https://aiweblifting.com wss://aiweblifting.com; form-action 'self'; base-uri 'none'; manifest-src 'self'; upgrade-insecure-requests; frame-src https://aiweblifting.com; media-src https://aiweblifting.com https://storage.googleapis.com"

ID_ORG, ID_OWNER, ID_SITE = SITE + '/#organization', SITE + '/#owner', SITE + '/#website'
ORG = {"@type": "Organization", "@id": ID_ORG, "name": NAME, "url": SITE + "/",
       "logo": {"@type": "ImageObject", "url": SITE + "/icon-512.png", "width": 512, "height": 512},
       "email": MAIL, "founder": {"@id": ID_OWNER}}
OWNER = {"@type": "Person", "@id": ID_OWNER, "name": OWNER_NAME, "worksFor": {"@id": ID_ORG}}
WEBSITE = {"@type": "WebSite", "@id": ID_SITE, "name": NAME, "url": SITE + "/", "inLanguage": "pl-PL",
           "publisher": {"@id": ID_ORG}}

# Wyłącznie źródła OTWARTE i sprawdzone (data odczytu w raporcie). Rozporządzenia (UE) 2026/1455 nie podajemy –
# EUR-Lex był niedostępny z środowiska pracy, więc twierdzenia nie zweryfikowano.
SRC = {
    'akcyza': ('Ustawa z dnia 6 grudnia 2008 r. o podatku akcyzowym (tekst jedn. Dz.U. 2026 poz. 412, ze zm.)',
               'https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20260000412'),
    'op': ('Ustawa z dnia 29 sierpnia 1997 r. – Ordynacja podatkowa (tekst jedn. Dz.U. 2026 poz. 622, ze zm.)',
           'https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20260000622'),
    'vat': ('Ustawa z dnia 11 marca 2004 r. o podatku od towarów i usług (tekst jedn. Dz.U. 2026 poz. 1263)',
            'https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20260001263'),
    'mf': ('Interpretacja ogólna nr PAD6.8101.1.2026 Ministra Finansów i Gospodarki z dnia 26 lutego 2026 r. (Dz. Urz. MFiG 2026 poz. 19)',
           'https://www.gov.pl/web/finanse/interpretacja-ogolna-nr-pad6810112026-ministra-finansow-i-gospodarki-z-dnia-26-lutego-2026-r-w-sprawie-stosowania-obnizonych-stawek-podatku-akcyzowego-o-ktorych-mowa-w-art-105-pkt-1a-lit-a-i-pkt-1b-ustawy-o-podatku-akcyzowym-na-samochody-osobowe-okreslane-mianem-miekka-hybryda-mhev'),
    'puesc': ('PUESC – „Złóż deklarację akcyzową od samochodu i uzyskaj potwierdzenie zapłaty”',
              'https://puesc.gov.pl/uslugi/zloz-deklaracje-akcyzowa-od-samochodu-i-uzyskaj-potwierdzenie-zaplaty'),
    'nbp': ('Narodowy Bank Polski – API kursów walut (tabela A)', 'https://api.nbp.pl/'),
    'rej': ('Rozporządzenie Ministra Infrastruktury w sprawie wysokości opłat za wydanie dowodu rejestracyjnego, pozwolenia czasowego i tablic (tekst jedn. Dz.U. 2025 poz. 553)',
            'https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20250000553'),
    'bad': ('Rozporządzenie Ministra Infrastruktury z dnia 3 września 2025 r. zmieniające rozporządzenie w sprawie opłat za badania techniczne pojazdów (Dz.U. 2025 poz. 1223)',
            'https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20250001223'),
    'prd': ('Ustawa z dnia 20 czerwca 1997 r. – Prawo o ruchu drogowym (tekst jedn. Dz.U. 2024 poz. 1251, ze zm.), art. 73aa',
            'https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20240001251'),
    'oc': ('Ustawa z dnia 22 maja 2003 r. o ubezpieczeniach obowiązkowych, UFG i PBUK (tekst jedn. Dz.U. 2026 poz. 783)',
           'https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20260000783'),
}


def e(s):
    return html.escape(s, quote=True)


def src_list(keys):
    return '<ul class="sources">' + ''.join(
        f'<li><a href="{SRC[k][1]}" rel="noopener">{e(SRC[k][0])}</a></li>' for k in keys) + '</ul>'


def graph_json(nodes):
    return '<script type="application/ld+json">\n' + json.dumps({"@context": "https://schema.org", "@graph": nodes},
                                                                ensure_ascii=False, indent=1) + '\n</script>\n'


def webpage_node(path, title, desc, crumb=True, kind='WebPage'):
    url = SITE + path
    n = {"@type": kind, "@id": url, "url": url, "name": title, "description": desc, "inLanguage": "pl-PL",
         "isPartOf": {"@id": ID_SITE}, "dateModified": TODAY_ISO}
    if crumb:
        n["breadcrumb"] = {"@id": url + "#breadcrumb"}
    return n


def head(*, title, desc, path, extra=None, robots='index,follow,max-image-preview:large', og_type='website',
         preconnect_nbp=False, scripts=(), crumbs=None, kind='WebPage', nowebpage=False):
    assert len(title) <= 60 and len(title) >= 30, (len(title), title)
    assert 120 <= len(desc) <= 158, (len(desc), desc)
    url = SITE + path
    nodes = [ORG, OWNER, WEBSITE]
    if not nowebpage:
        nodes.append(webpage_node(path, title, desc, crumb=bool(crumbs), kind=kind))
    if crumbs:
        nodes.append({"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p} for i, (n, p) in enumerate(crumbs)]})
    nodes += extra or []
    ld = '' if nowebpage and not extra else graph_json(nodes)
    sc = ''.join(f'<script src="{s}" defer></script>\n' for s in scripts)
    pre = '<link rel="preconnect" href="https://api.nbp.pl" crossorigin>\n' if preconnect_nbp else ''
    return f'''<!doctype html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#0f6b5c">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="pl_PL">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="kalkulatorakcyzy.pl – kalkulator akcyzy na samochód z kursem NBP">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{SITE}/og-image.png">
{pre}<link rel="stylesheet" href="/assets/app.css">
{sc}{ld}</head>
'''


def header():
    return f'''<body>
<a class="skip" href="#tresc">Przejdź do treści</a>
<header class="site-header">
  <div class="wrap header-in">
    <a href="/" class="brand" aria-label="{NAME} – strona główna">
      <img src="/favicon.svg" alt="" width="28" height="28" fetchpriority="high">
      <span>kalkulator<b>akcyzy</b>.pl</span>
    </a>
    <nav class="nav" aria-label="Menu">
      <a class="nav-x" href="/#kalkulator">Kalkulator</a>
      <a class="nav-x" href="/#poradniki">Poradniki</a>
      <a class="nav-x" href="/#faq">FAQ</a>
      <a href="/kontakt">O serwisie</a>
    </nav>
  </div>
</header>
'''


def footer():
    return f'''<footer class="site-footer">
  <div class="wrap">
    <aside class="ad" aria-labelledby="adTitle">
      <p class="ad-k">Reklama</p>
      <p class="ad-t" id="adTitle">Twoja reklama tutaj</p>
      <p class="ad-d">Import aut, komis, transport lawetą? Dotrzyj do osób, które właśnie sprowadzają samochód.</p>
      <a class="btn btn-ghost" href="/kontakt#reklama">Napisz do nas</a>
    </aside>
    <p class="disc">Strona może zawierać linki partnerskie. Jeśli coś kupisz przez taki link, możemy otrzymać prowizję – bez dodatkowych kosztów dla Ciebie.</p>
    <p class="disc">Stan prawny na: {LEGAL} · Ostatnia aktualizacja: <time datetime="{TODAY_ISO}">{TODAY_PL}</time> · Kursy walut: API Narodowego Banku Polskiego (tabela A). Serwis ma charakter informacyjny – to nie jest porada prawna ani podatkowa.</p>
    <nav class="foot-nav" aria-label="Stopka">
      <a href="/kontakt">O serwisie i kontakt</a>
      <a href="/polityka-prywatnosci">Polityka prywatności i cookies</a>
      <a href="/polityka-prywatnosci#regulamin">Regulamin</a>
    </nav>
    <p class="disc">Zobacz też: <a href="https://karaufg.pl/">karaufg.pl – kalkulator kary UFG za brak OC</a></p>
    <p class="disc">© 2026 {NAME}</p>
  </div>
</footer>
<script src="https://aiweblifting.com/widget.js" data-client="kalkulatorakcyzy-pl" data-token="e53edbf9-1969-4806-9059-5915ed634827" async></script>
</body>
</html>
'''


def breadcrumb_html(items):
    return '<nav class="crumbs" aria-label="Okruszki"><ol>' + ''.join(
        (f'<li><a href="{p}">{e(n)}</a></li>' if i < len(items) - 1 else f'<li aria-current="page">{e(n)}</li>')
        for i, (n, p) in enumerate(items)) + '</ol></nav>'


def faq_node(url, faqs):
    return {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def faq_html(faqs):
    return '\n'.join(f'      <details class="faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faqs)
