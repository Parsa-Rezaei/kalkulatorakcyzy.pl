from common import *

SLUG = 'koszt-rejestracji-auta-z-zagranicy'
PATH = '/' + SLUG
TITLE = 'Koszt rejestracji auta z zagranicy 2026 – akcyza, SKP, OC'
DESC = 'Ile kosztuje rejestracja auta z zagranicy: akcyza, badanie techniczne 149 zł, opłaty urzędowe 160 zł i OC. Tabela kosztów i przykład.'
H1 = 'Koszt rejestracji auta z zagranicy w 2026 roku – ile zapłacisz łącznie'

FAQ = [
    ("Ile kosztuje rejestracja auta z Niemiec w 2026 roku?",
     "Opłaty urzędowe przy standardowej rejestracji wynoszą 160 zł: dowód rejestracyjny 54 zł, tablice 80 zł, pozwolenie czasowe 13,50 zł i nalepki 12,50 zł (Dz.U. 2025 poz. 553). Dochodzą akcyza, badanie techniczne i OC."),
    ("Ile kosztuje badanie techniczne auta z instalacją LPG?",
     "245 zł: 149 zł za badanie samochodu osobowego plus 96 zł za badanie specjalistyczne instalacji gazowej (Dz.U. 2025 poz. 1223)."),
    ("Czy muszę mieć OC przed rejestracją auta?",
     "Posiadacz pojazdu mechanicznego musi mieć OC (art. 23 ust. 1 ustawy o ubezpieczeniach obowiązkowych). Umowę można zawrzeć przed zarejestrowaniem pojazdu, a ochrona ma się zacząć najpóźniej z chwilą rejestracji lub przed wprowadzeniem auta do ruchu (art. 39 ust. 3 pkt 2). Warunki sprawdź u ubezpieczyciela."),
    ("W jakim terminie trzeba zarejestrować auto sprowadzone z UE?",
     "Wniosek o rejestrację składasz w ciągu 30 dni od sprowadzenia pojazdu do Polski (art. 73aa ust. 1 pkt 3 Prawa o ruchu drogowym). AKC-U/S składasz w 14 dni, a akcyzę płacisz w 30 dni od dnia powstania obowiązku podatkowego."),
    ("Ile kosztują tablice indywidualne?",
     "1000 zł zamiast 80 zł za zwykłe tablice samochodowe, czyli 920 zł więcej (Dz.U. 2025 poz. 553, § 4 ust. 1 pkt 1 i 4)."),
]

COSTS = [
    ('Akcyza', 'od 0% do 18,6% podstawy', 'art. 105, 109a, 163a ustawy o podatku akcyzowym'),
    ('Badanie techniczne samochodu osobowego', '149,00 zł', 'Dz.U. 2025 poz. 1223'),
    ('Dopłata za instalację gazową (LPG/CNG)', '+96,00 zł (razem 245 zł)', 'Dz.U. 2025 poz. 1223'),
    ('Badanie specjalistyczne po wypadku lub kolizji', '143,00 zł', 'Dz.U. 2025 poz. 1223'),
    ('Dowód rejestracyjny', '54,00 zł', 'Dz.U. 2025 poz. 553, § 2'),
    ('Tablice samochodowe (komplet)', '80,00 zł', 'Dz.U. 2025 poz. 553, § 4 ust. 1 pkt 1'),
    ('Pozwolenie czasowe', '13,50 zł', 'Dz.U. 2025 poz. 553, § 3 ust. 1 pkt 1'),
    ('Nalepki legalizacyjne', '12,50 zł', 'Dz.U. 2025 poz. 553, § 4 ust. 1 pkt 9'),
    ('Razem opłaty urzędowe (standardowa rejestracja)', '160,00 zł', 'suma powyższych czterech pozycji'),
    ('Tablice indywidualne zamiast zwykłych', '1000,00 zł (+920 zł)', 'Dz.U. 2025 poz. 553, § 4 ust. 1 pkt 4'),
]


def build():
    url = SITE + PATH
    crumbs = [('Strona główna', '/'), ('Koszt rejestracji auta z zagranicy', PATH)]
    art = {"@type": "Article", "@id": url + "#article", "headline": H1, "description": DESC, "inLanguage": "pl-PL",
           "datePublished": TODAY_ISO, "dateModified": TODAY_ISO, "mainEntityOfPage": {"@id": url},
           "image": SITE + "/og-image.png", "author": {"@id": ID_OWNER}, "publisher": {"@id": ID_ORG}}
    rows = '\n'.join(
        f'          <tr{" class=\"strong\"" if a.startswith("Razem") else ""}><th scope="row">{e(a)}</th><td class="num">{e(b)}</td><td>{e(c)}</td></tr>'
        for a, b, c in COSTS)
    return head(title=TITLE, desc=DESC, path=PATH, og_type='article', crumbs=crumbs,
                extra=[art, faq_node(url, FAQ)]) + header() + f'''<main id="tresc" class="wrap page article">
  {breadcrumb_html(crumbs)}
  <h1>{e(H1)}</h1>
  <p class="meta">Autor: {OWNER_NAME}, {NAME} · Stan prawny na: {LEGAL} · Ostatnia aktualizacja: <time datetime="{TODAY_ISO}">{TODAY_PL}</time></p>
  <section class="summary" aria-labelledby="skrot">
    <h2 id="skrot">W skrócie</h2>
    <p>Rejestracja auta sprowadzonego z UE kosztuje w urzędzie <b>160 zł</b> (dowód 54 zł, tablice 80 zł, pozwolenie czasowe 13,50 zł, nalepki 12,50 zł). Badanie techniczne to <b>149 zł</b> (z LPG/CNG 245 zł). Do tego dochodzi <b>akcyza</b> (3,1%, 18,6% lub inna stawka) i OC. Wniosek o rejestrację składasz w ciągu 30 dni od sprowadzenia auta.</p>
  </section>
  <p><a class="btn btn-primary" href="/#kalkulator">Oblicz akcyzę i koszt całkowity w kalkulatorze</a></p>

  <h2>Tabela kosztów rejestracji auta z zagranicy</h2>
  <div class="card">
    <table class="tbl">
      <caption>Koszty urzędowe i podatkowe przy rejestracji samochodu osobowego sprowadzonego z UE (kwoty z rozporządzeń, stan na {LEGAL})</caption>
      <thead><tr><th scope="col">Pozycja</th><th scope="col" class="num">Kwota</th><th scope="col">Podstawa</th></tr></thead>
      <tbody>
{rows}
      </tbody>
    </table>
  </div>
  <p>Kwoty opłat urzędowych dotyczą standardowej rejestracji. Cenę tłumaczenia przysięgłego umowy lub dowodu ustala tłumacz, więc nie podajemy jej jako stałej kwoty – w kalkulatorze wpiszesz własną.</p>

  <h2>Przykład: Volkswagen Golf 1.5 TSI z Niemiec</h2>
  <ul>
    <li>Cena 9500 EUR, wjazd do Polski w sobotę 12.12.2026 r., kurs z piątku 11.12.2026 r. (tabela 241/A/NBP/2026): 1 EUR = 4,4788 zł.</li>
    <li>Podstawa akcyzy: 9500 × 4,4788 = 42 548,60 zł → 42 549 zł. Akcyza 3,1% = <b>1319 zł</b>.</li>
    <li>Badanie techniczne: <b>149 zł</b>. Opłaty urzędowe za rejestrację: <b>160 zł</b>.</li>
    <li>Razem: 1319 + 149 + 160 = <b>1628 zł</b> (bez tłumaczenia, OC i transportu). Przy instalacji LPG badanie kosztuje 245 zł, czyli razem 1724 zł.</li>
  </ul>

  <h2>Kolejność działań</h2>
  <ol class="steps">
    <li><b>Akcyza:</b> złóż AKC-U/S w 14 dni i zapłać akcyzę w 30 dni od wjazdu – najpóźniej w dniu rejestracji. Instrukcja: <a href="/poradnik/akc-us-jak-wypelnic">AKC-U/S krok po kroku</a>.</li>
    <li><b>Badanie techniczne</b> na stacji kontroli pojazdów (149 zł, z LPG/CNG 245 zł).</li>
    <li><b>OC</b> – wykup ubezpieczenie przed wizytą w wydziale komunikacji (szczegóły niżej).</li>
    <li><b>Rejestracja:</b> wniosek w ciągu 30 dni od sprowadzenia auta z UE; w razie importu spoza UE – od dopuszczenia do obrotu przez KAS (art. 73aa ust. 1 Prawa o ruchu drogowym).</li>
  </ol>

  <h2>OC na dzień rejestracji</h2>
  <p>Posiadacz pojazdu mechanicznego jest obowiązany zawrzeć umowę obowiązkowego ubezpieczenia OC (art. 23 ust. 1 ustawy o ubezpieczeniach obowiązkowych). Umowę można zawrzeć jeszcze przed zarejestrowaniem pojazdu, a odpowiedzialność ubezpieczyciela może zacząć się najpóźniej z chwilą rejestracji lub przed wprowadzeniem pojazdu do ruchu (art. 39 ust. 3 pkt 2). Dlatego warto mieć polisę przed wizytą w urzędzie.</p>
  <p>Brak OC grozi karą z Ubezpieczeniowego Funduszu Gwarancyjnego – jej wysokość policzysz w kalkulatorze <a href="https://karaufg.pl/">karaufg.pl</a>.</p>
  <div class="partners-inline">
    <a class="partner" href="{OMINIMO}" target="_blank" rel="sponsored noopener">
      <span class="partner-t">Sprawdź ofertę OC w Ominimo</span>
      <span class="partner-l">Reklama · link partnerski</span>
    </a>
  </div>

  <h2>Co wpływa na koszt rejestracji</h2>
  <ul>
    <li><b>Napęd i pojemność silnika</b> – decydują o stawce akcyzy; samochody elektryczne są zwolnione (art. 109a). Sprawdź <a href="/poradnik/akcyza-hybryda-elektryk-2026">akcyzę na hybrydę i auto elektryczne</a>.</li>
    <li><b>Kurs NBP z dnia wjazdu</b> – od niego zależy podstawa w złotych. Zasady opisuje <a href="/poradnik/podstawa-akcyzy-wartosc-celna">poradnik o podstawie akcyzy</a>.</li>
    <li><b>Instalacja gazowa</b> – dodatkowe badanie specjalistyczne 96 zł.</li>
    <li><b>Tablice indywidualne</b> – 1000 zł zamiast 80 zł.</li>
    <li><b>Kraj zakupu</b> – przy zakupie w Niemczech zobacz <a href="/poradnik/akcyza-auto-z-niemiec">akcyzę za auto z Niemiec</a>.</li>
  </ul>

  <h2>Najczęstsze pytania</h2>
{faq_html(FAQ)}
  <h2>Źródła</h2>
  {src_list(['rej', 'bad', 'akcyza', 'prd', 'oc'])}
  <p class="small">Strona ma charakter informacyjny i nie jest poradą prawną ani podatkową. Link do Ominimo jest linkiem partnerskim – za zakup przez niego możemy otrzymać prowizję. <a href="/kontakt#zasady">Jak przygotowujemy treści</a>.</p>
</main>

''' + footer()
