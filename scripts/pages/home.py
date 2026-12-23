from common import *

FAQ = [
    ("Ile wynosi akcyza na samochód w 2026 i 2027 roku?",
     "3,1% podstawy opodatkowania przy silniku do 2000 cm³ i 18,6% powyżej 2000 cm³. Hybrydy bez wtyczki (HEV, MHEV) do 2000 cm³ płacą 1,55%, hybrydy (także plug-in) 2001–3500 cm³ – 9,3%, hybryda powyżej 3500 cm³ – 18,6%. Auta elektryczne, wodorowe i hybrydy plug-in do 2000 cm³ są zwolnione (art. 105, 109a i 163a ustawy o podatku akcyzowym)."),
    ("Czy stawki akcyzy na samochody zmieniają się od 2027 roku?",
     f"Według ustaw zmieniających ustawę o podatku akcyzowym ogłoszonych w 2026 r. (Dz.U. 2026 poz. 414, 846, 1206, 1398 i 1540) stawki z art. 105 ani zwolnienia z art. 109a i 163a nie zmieniają się od 1.01.2027. Zwolnienie hybryd plug-in do 2000 cm³ obowiązuje do 31.12.2029 r. Sprawdzone: {TODAY_PL}."),
    ("Jaka jest akcyza na hybrydę w 2026 roku?",
     "Hybrydy bez wtyczki (HEV, MHEV) do 2000 cm³ płacą 1,55%, hybrydy (także plug-in) o pojemności 2001–3500 cm³ – 9,3%, hybryda powyżej 3500 cm³ – 18,6%. Hybrydy plug-in do 2000 cm³ są zwolnione (0%) do 31.12.2029 r. (art. 105 i 163a ustawy o podatku akcyzowym)."),
    ("Kiedy akcyza wynosi 3,1%, a kiedy 18,6%?",
     "Decyduje pojemność silnika z pola P.1 dowodu rejestracyjnego. Do 2000 cm³ włącznie stawka wynosi 3,1%, od 2001 cm³ – 18,6% (art. 105 ustawy o podatku akcyzowym). Różnica przy podstawie 50 000 zł to 7750 zł."),
    ("Czy samochód elektryczny płaci akcyzę?",
     "Nie. Samochody elektryczne i napędzane wodorem są zwolnione z akcyzy (art. 109a ustawy o podatku akcyzowym). Do rejestracji potrzebujesz zaświadczenia o zwolnieniu z urzędu skarbowego."),
    ("Czy miękka hybryda (MHEV) płaci 1,55%?",
     "Tak, według interpretacji ogólnej Ministra Finansów i Gospodarki nr PAD6.8101.1.2026 z 26 lutego 2026 r. miękkie hybrydy mogą korzystać ze stawek 1,55% i 9,3%, bo wystarczy współdziałanie silnika spalinowego i elektrycznego. Zachowaj dokumentację producenta potwierdzającą napęd."),
    ("Jaki kurs NBP przyjąć do akcyzy za samochód?",
     "Kurs średni NBP (tabela A) z dnia powstania obowiązku podatkowego – zwykle z dnia wjazdu auta do Polski. Jeśli tego dnia NBP nie ogłosił kursu (weekend, święto), stosujesz ostatni kurs ogłoszony przed tym dniem (art. 104 ust. 12–13 ustawy o podatku akcyzowym)."),
    ("Ile mam czasu na AKC-U/S i zapłatę akcyzy?",
     "14 dni na złożenie deklaracji i 30 dni na zapłatę akcyzy, licząc od dnia powstania obowiązku podatkowego – w obu przypadkach najpóźniej w dniu rejestracji auta (art. 106 ust. 2 i 3 ustawy o podatku akcyzowym). Termin w sobotę lub dzień wolny przechodzi na najbliższy dzień roboczy."),
    ("Jak złożyć AKC-U/S przez internet?",
     "Na PUESC (puesc.gov.pl) wybierz formularz AKC-US (1) – to aktualna wersja deklaracji potocznie zwanej AKC-U/S. Podpisz ją profilem zaufanym, kwalifikowanym podpisem, certyfikatem celnym albo kwotą przychodu z PIT, wyślij i zapłać akcyzę. Osoba prywatna może też złożyć deklarację na papierze w urzędzie skarbowym."),
    ("Jak liczy się akcyzę za auto z USA?",
     "Podstawa akcyzy to wartość celna powiększona o cło i o koszty transportu do pierwszego miejsca przeznaczenia w Polsce (art. 104 ust. 1 pkt 3 i ust. 4 ustawy o podatku akcyzowym). Cło zależy od taryfy i pochodzenia auta – kalkulator przyjmuje 10% i pozwala wskazać 0% przy preferencji; stawkę potwierdź w odprawie (ISZTAR). VAT 23% liczy się od wartości celnej, cła i akcyzy."),
    ("Czy płacę VAT za używane auto z Niemiec?",
     "Nie, jeśli auto nie jest nowym środkiem transportu. Nowy środek transportu to pojazd lądowy, który przejechał nie więcej niż 6000 km albo od dopuszczenia do użytku minęło nie więcej niż 6 miesięcy (art. 2 pkt 10 lit. a ustawy o VAT) – wtedy w Polsce płacisz VAT od wewnątrzwspólnotowego nabycia."),
    ("Co jeśli wpiszę zaniżoną cenę w umowie?",
     "Jeśli cena bez uzasadnionej przyczyny znacznie odbiega od średniej wartości rynkowej, urząd wezwie Cię do zmiany lub wyjaśnień, a potem sam określi podstawę. Gdy opinia biegłego różni się od Twojej podstawy o co najmniej 33%, kosztami biegłego obciążony jesteś Ty (art. 104 ust. 8–10)."),
    ("Czy kalkulator zastępuje doradcę podatkowego?",
     "Nie. Wynik ma charakter informacyjny i nie jest poradą prawną ani podatkową. Kwotę akcyzy wykazujesz sam w deklaracji, a urząd skarbowy może ją zweryfikować."),
]

TITLE = 'Kalkulator akcyzy na samochód 2026/2027 – kurs NBP i AKC-U/S'
DESC = 'Oblicz akcyzę za auto z Niemiec, UE i USA z kursem NBP z dnia wjazdu. Stawki 3,1% i 18,6%, hybrydy, elektryki i dane do AKC-U/S.'

RATES = [  # tylko wartości zweryfikowane w ustawie (art. 105, 109a, 163a)
    ('Spalinowy, silnik do 2000 cm³', '3,1%'),
    ('Spalinowy, silnik powyżej 2000 cm³', '18,6%'),
    ('Hybryda bez wtyczki (HEV, MHEV), do 2000 cm³', '1,55%'),
    ('Hybryda (także plug-in), 2001–3500 cm³', '9,3%'),
    ('Hybryda, powyżej 3500 cm³', '18,6%'),
    ('Hybryda plug-in, do 2000 cm³', '0% (do 31.12.2029)'),
    ('Elektryczny, wodorowy', '0%'),
]

SUMMARY = f'''<section class="summary" aria-labelledby="skrot">
      <h2 id="skrot">W skrócie</h2>
      <p>Akcyza na samochód osobowy to <b>3,1%</b> podstawy przy silniku do 2000 cm³ i <b>18,6%</b> powyżej 2000 cm³. Cenę w euro lub dolarach przeliczasz po kursie NBP z dnia wjazdu do Polski, deklarację AKC-U/S składasz w 14 dni, a akcyzę płacisz w 30 dni. Stan na {LEGAL}: ustawy z 2026 r. nie zmieniają tych stawek od 1.01.2027.</p>
      <table class="tbl rates">
        <caption>Stawki akcyzy na samochody osobowe (art. 105, 109a i 163a ustawy o podatku akcyzowym)</caption>
        <thead><tr><th scope="col">Samochód</th><th scope="col" class="num">Stawka</th></tr></thead>
        <tbody>
''' + '\n'.join(f'          <tr><th scope="row">{a}</th><td class="num">{b}</td></tr>' for a, b in RATES) + '''
        </tbody>
      </table>
    </section>'''

STAWKI = f'''    <article id="stawki">
      <h2>Stawki akcyzy na samochody osobowe w 2026 i 2027 roku</h2>
      <p>O stawce decydują rodzaj napędu i pojemność skokowa silnika spalinowego (pole P.1 dowodu rejestracyjnego). Podstawa prawna: art. 105, 109a i 163a ustawy z 6 grudnia 2008 r. o podatku akcyzowym. Przepisy ustaw zmieniających ogłoszonych w 2026 r. (Dz.U. 2026 poz. 414, 846, 1206, 1398 i 1540) nie zmieniają tych stawek od 1.01.2027.</p>
      <div class="card">
        <table class="tbl">
          <caption>Stawki akcyzy według napędu i pojemności silnika</caption>
          <thead><tr><th scope="col">Rodzaj samochodu</th><th scope="col">Pojemność silnika</th><th scope="col" class="num">Stawka</th></tr></thead>
          <tbody>
            <tr><th scope="row">Elektryczny (BEV) i wodorowy (FCEV)</th><td>bez znaczenia</td><td class="num">0% (zwolnienie)</td></tr>
            <tr><th scope="row">Hybryda plug-in (PHEV)</th><td>do 2000 cm³</td><td class="num">0% (zwolnienie)</td></tr>
            <tr><th scope="row">Hybryda klasyczna / miękka (HEV, MHEV)</th><td>do 2000 cm³</td><td class="num">1,55%</td></tr>
            <tr><th scope="row">Spalinowy (benzyna, diesel, LPG)</th><td>do 2000 cm³</td><td class="num">3,1%</td></tr>
            <tr><th scope="row">Hybryda (HEV, MHEV, PHEV)</th><td>2001–3500 cm³</td><td class="num">9,3%</td></tr>
            <tr><th scope="row">Spalinowy (benzyna, diesel, LPG)</th><td>powyżej 2000 cm³</td><td class="num">18,6%</td></tr>
            <tr><th scope="row">Hybryda (HEV, MHEV, PHEV)</th><td>powyżej 3500 cm³</td><td class="num">18,6%</td></tr>
          </tbody>
        </table>
      </div>
      <p class="mt-3">Zwolnienie hybryd plug-in do 2000 cm³ obowiązuje „w okresie do dnia 31 grudnia 2029 r.” (art. 163a ust. 1). Miękkie hybrydy (MHEV): interpretacja ogólna Ministra Finansów i Gospodarki nr PAD6.8101.1.2026 z 26 lutego 2026 r. potwierdza, że mogą korzystać ze stawek 1,55% i 9,3%. Zachowaj dokumenty potwierdzające napęd hybrydowy.</p>
      <p>Podstawę opodatkowania i kwotę akcyzy zaokrągla się do pełnych złotych: końcówki poniżej 50 groszy pomija się, a 50 groszy i więcej podwyższa do pełnego złotego (art. 63 § 1 Ordynacji podatkowej).</p>
      <p class="src">Źródło: art. 105, 109a i 163a ustawy o podatku akcyzowym (Dz.U. 2026 poz. 412), stan na {LEGAL}.</p>
    </article>'''

KURS = '''    <article id="kurs-nbp">
      <h2>Jaki kurs NBP do akcyzy? Zasada z art. 104 ust. 12–13</h2>
      <p>Kwotę z umowy lub faktury wyrażoną w walucie obcej przeliczasz na złote po <b>kursie średnim NBP (tabela A) ogłoszonym w dniu powstania obowiązku podatkowego</b>. Przy zakupie w UE jest to co do zasady dzień przywozu auta do Polski. Jeżeli w tym dniu NBP nie ogłosił kursu, stosujesz <b>ostatni kurs ogłoszony przed tym dniem</b>.</p>
      <p><b>Przykład:</b> auto wjechało do Polski w sobotę 12.12.2026 r. NBP nie publikuje tabel w weekendy, więc stosujesz kurs z piątku 11.12.2026 r. – tabela nr 241/A/NBP/2026, 1 EUR = 4,4788 zł. Kalkulator sprawdza to sam: pyta API NBP o dzień wjazdu, a gdy tabeli nie ma (odpowiedź 404), cofa się dzień po dniu do ostatniej opublikowanej tabeli i pokazuje jej numer.</p>
      <p>NBP publikuje tabelę A w dni robocze w ciągu dnia. Jeśli liczysz akcyzę rano w dniu wjazdu, kalkulator oznaczy wynik jako wstępny – odśwież go po publikacji.</p>
      <p>Przy odprawie celnej w Polsce wartość celną przelicza się po <b>kursie celnym</b>; kalkulator wyznacza go z tabeli A NBP z przedostatniej środy poprzedniego miesiąca (przed odprawą porównaj go z wykazem kursów na podatki.gov.pl).</p>
      <p class="src">Źródło: art. 104 ust. 12–13 ustawy o podatku akcyzowym; kursy: <a href="https://api.nbp.pl/" rel="noopener">API NBP</a>.</p>
    </article>'''

USA = '''    <article id="import-usa">
      <h2>Import spoza UE (np. z USA): cło, akcyza i VAT krok po kroku</h2>
      <ol>
        <li><b>Wartość celna</b> = cena zakupu + koszty do granicy UE (opłaty aukcyjne, transport, fracht, ubezpieczenie).</li>
        <li><b>Cło</b> = stawka celna × wartość celna. Stawka zależy od taryfy celnej i pochodzenia auta; kalkulator przyjmuje 10% i pozwala wskazać 0% przy preferencji. Stawkę i kod CN potwierdź w ISZTAR lub z agencją celną – to założenie kalkulatora, nie gwarancja.</li>
        <li><b>Akcyza</b> = stawka × (wartość celna + cło + koszty transportu do pierwszego miejsca przeznaczenia w Polsce, jeśli nie są już w wartości celnej) – art. 104 ust. 1 pkt 3 i ust. 4 ustawy o podatku akcyzowym.</li>
        <li><b>VAT</b> = 23% × (wartość celna + cło + akcyza + koszty dostarczenia do pierwszego miejsca przeznaczenia w kraju). Stawka 23% wynika z art. 146aa ustawy o VAT.</li>
      </ol>
      <p><b>Odprawa w Bremerhaven:</b> cło i niemiecki VAT importowy płacisz w Niemczech (kalkulator przyjmuje 19% od wartości celnej z cłem – potwierdź z agencją celną). Akcyzę rozliczasz w Polsce w deklaracji AKC-U/S, a jej podstawą jest wartość celna z cłem i kosztami transportu do miejsca odprawy (art. 104 ust. 6 ustawy o podatku akcyzowym).</p>
      <p>Pierwszy znak numeru VIN wskazuje kraj producenta: <b>1, 4 i 5 to USA</b>, 2 – Kanada, 3 – Meksyk, J – Japonia, K – Korea. To wskazówka – o pochodzeniu decydują dokumenty.</p>
    </article>'''

TERMINY = '''    <article id="terminy">
      <h2>Terminy: AKC-U/S w 14 dni, zapłata w 30 dni</h2>
      <ul>
        <li>Deklarację <b>AKC-U/S</b> (aktualny formularz: AKC-US (1) na PUESC) składasz w ciągu <b>14 dni</b> od dnia powstania obowiązku podatkowego, nie później niż w dniu rejestracji auta (art. 106 ust. 2).</li>
        <li>Akcyzę płacisz w ciągu <b>30 dni</b> od dnia powstania obowiązku podatkowego, nie później niż w dniu rejestracji auta (art. 106 ust. 3).</li>
        <li>Gdy ostatni dzień terminu do wykonania czynności wypada w sobotę lub dzień ustawowo wolny od pracy, termin upływa w najbliższym dniu roboczym (art. 12 § 5 Ordynacji podatkowej). Kalkulator uwzględnia to automatycznie.</li>
        <li>Osoba prywatna może złożyć deklarację elektronicznie albo na papierze w urzędzie skarbowym (art. 106 ust. 3d–3e).</li>
        <li>Przy imporcie z odprawą w Polsce akcyzę wykazuje się w zgłoszeniu celnym – AKC-U/S nie składasz.</li>
      </ul>
      <p class="src">Źródło: art. 106 ustawy o podatku akcyzowym; art. 12 § 5 Ordynacji podatkowej; PUESC.</p>
    </article>'''


def build(calc_html):
    url = SITE + '/'
    crumbs = [('Strona główna', '/')]
    app = {"@type": "WebApplication", "@id": SITE + "/#kalkulator", "name": "Kalkulator akcyzy na samochód 2026/2027",
           "url": url, "applicationCategory": "FinanceApplication", "operatingSystem": "Dowolny (przeglądarka)",
           "inLanguage": "pl-PL", "isAccessibleForFree": True,
           "description": "Kalkulator akcyzy za samochód sprowadzony z UE i spoza UE: kurs średni NBP z dnia wjazdu (art. 104 ust. 12–13 ustawy o podatku akcyzowym), stawki, cło i VAT dla importu, terminy AKC-U/S i koszty rejestracji.",
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "PLN"},
           "publisher": {"@id": ID_ORG}, "dateModified": TODAY_ISO}
    extra = [app, faq_node(url, [(q, a) for q, a in FAQ])]
    return head(title=TITLE, desc=DESC, path='/', crumbs=crumbs, extra=extra, preconnect_nbp=True,
                scripts=('/assets/partners.js', '/assets/app.js')) + header() + f'''<noscript><div class="noscript-msg">Kalkulator wymaga włączonej obsługi JavaScript. Stawki, wzór i przykłady poniżej działają bez niego.</div></noscript>

<main id="tresc">
  <section class="hero wrap">
    <p class="eyebrow">Stan prawny na: <span id="legalDate">{LEGAL}</span> · Ostatnia aktualizacja: <time datetime="{TODAY_ISO}">{TODAY_PL}</time></p>
    <h1>Kalkulator akcyzy na samochód 2026/2027 z kursem NBP z dnia wjazdu</h1>
    {SUMMARY}
    <p class="lead">Wpisz cenę i pojemność silnika – zobacz akcyzę.</p>
  </section>

{calc_html}
  <section class="wrap content">
    <article id="jak-liczymy">
      <h2>Jak obliczyć akcyzę za samochód – wzór krok po kroku</h2>
      <p class="formula"><b>Akcyza</b> = zaokr.( zaokr.( cena × kurs NBP ) × stawka )</p>
      <ol class="steps">
        <li><b>Ustal dzień powstania obowiązku podatkowego</b> – przy zakupie w UE zwykle dzień wjazdu auta do Polski (art. 101 ust. 2 ustawy o podatku akcyzowym).</li>
        <li><b>Przelicz cenę na złote</b> po kursie średnim NBP z tabeli A z tego dnia; w weekend lub święto – po ostatnim kursie ogłoszonym wcześniej (art. 104 ust. 12–13).</li>
        <li><b>Zaokrąglij podstawę</b> do pełnych złotych: poniżej 50 gr w dół, od 50 gr w górę (art. 63 § 1 Ordynacji podatkowej).</li>
        <li><b>Pomnóż podstawę przez stawkę</b> z art. 105 (0%, 1,55%, 3,1%, 9,3% lub 18,6%) i znów zaokrąglij do pełnych złotych.</li>
        <li><b>Złóż AKC-U/S i zapłać</b> – 14 i 30 dni od dnia powstania obowiązku podatkowego (art. 106 ust. 2–3).</li>
      </ol>
      <p>Przy imporcie spoza UE podstawą jest wartość celna powiększona o cło i koszty transportu do pierwszego miejsca przeznaczenia w Polsce (art. 104 ust. 1 pkt 3 i ust. 4).</p>
    </article>

    <article id="przyklady">
      <h2>Przykłady obliczenia akcyzy (prawdziwe kursy NBP)</h2>
      <div class="example">
        <h3>Przykład 1: Volkswagen Golf 1.5 TSI (1498 cm³) z Niemiec</h3>
        <ul>
          <li>Cena z umowy: 9500 EUR, wjazd do Polski w sobotę 12.12.2026 r.</li>
          <li>Kurs: w sobotę NBP nie publikuje tabeli, więc stosujesz kurs z piątku – tabela 241/A/NBP/2026 z 11.12.2026 r.: 1 EUR = 4,4788 zł.</li>
          <li>Podstawa: 9500 × 4,4788 = 42 548,60 zł → <b>42 549 zł</b>.</li>
          <li>Akcyza 3,1%: 42 549 × 0,031 = 1319,02 zł → <b>1319 zł</b>.</li>
          <li>Terminy: 14. dzień (26.12) to święto, a 27.12 to niedziela, więc AKC-U/S składasz do <b>28.12.2026</b>. Zapłata do <b>11.01.2027</b>.</li>
        </ul>
      </div>
      <div class="example">
        <h3>Przykład 2: Toyota RAV4 2.5 Hybrid (2487 cm³) z Belgii</h3>
        <ul>
          <li>Cena z faktury: 24 000 EUR, wjazd do Polski w czwartek 10.12.2026 r.</li>
          <li>Kurs: tabela 240/A/NBP/2026 z 10.12.2026 r.: 1 EUR = 4,4515 zł.</li>
          <li>Podstawa: 24 000 × 4,4515 = <b>106 836 zł</b>.</li>
          <li>Akcyza 9,3% (hybryda 2001–3500 cm³): 106 836 × 0,093 = 9935,75 zł → <b>9936 zł</b>.</li>
          <li>Ten sam samochód z silnikiem 2000 cm³ zapłaciłby 1,55%, czyli 1656 zł.</li>
        </ul>
      </div>
    </article>

    <article id="co-dalej">
      <h2>Co dalej? Sprowadzenie auta w 4 krokach</h2>
      <ol class="steps">
        <li><b>Złóż AKC-U/S</b> (formularz AKC-US na puesc.gov.pl) w ciągu 14 dni od wjazdu do Polski. Przy odprawie celnej w Polsce akcyzę wykazuje agencja w zgłoszeniu celnym.</li>
        <li><b>Zapłać akcyzę</b> w ciągu 30 dni od wjazdu – najpóźniej w dniu rejestracji. Potwierdzenie zapłaty (PZAS) dostaniesz na PUESC.</li>
        <li><b>Zrób badanie techniczne</b> na stacji kontroli pojazdów (149 zł, z LPG/CNG 245 zł).</li>
        <li><b>Zarejestruj auto</b> w wydziale komunikacji w ciągu 30 dni od sprowadzenia z UE (przy imporcie spoza UE – od dopuszczenia do obrotu); opłaty urzędowe to 160 zł. Szczegóły: <a href="/koszt-rejestracji-auta-z-zagranicy">koszt rejestracji auta z zagranicy</a>.</li>
      </ol>
      <h3>Dokumenty do rejestracji</h3>
      <ul>
        <li>umowa kupna lub faktura (z tłumaczeniem, jeśli jest w obcym języku),</li>
        <li>zagraniczny dowód rejestracyjny i tablice, jeśli auto je miało,</li>
        <li>zaświadczenie o badaniu technicznym,</li>
        <li>potwierdzenie zapłaty akcyzy lub zaświadczenie o zwolnieniu,</li>
        <li>przy imporcie spoza UE – dokument odprawy celnej,</li>
        <li>dowód osobisty i wniosek o rejestrację.</li>
      </ul>
    </article>

{STAWKI}

{KURS}

{USA}

{TERMINY}

    <article id="poradniki">
      <h2>Poradniki o akcyzie na samochód</h2>
      <ul class="guides">
        <li><a href="/poradnik/akc-us-jak-wypelnic"><b>AKC-U/S – jak wypełnić i złożyć krok po kroku</b><span>Formularz AKC-US na PUESC, podpis, zapłata, PZAS, terminy 14 i 30 dni.</span></a></li>
        <li><a href="/poradnik/akcyza-hybryda-elektryk-2026"><b>Akcyza na hybrydę i auto elektryczne 2026</b><span>Stawki 0%, 1,55%, 9,3%, mild hybrid, plug-in, zaświadczenie o zwolnieniu.</span></a></li>
        <li><a href="/poradnik/podstawa-akcyzy-wartosc-celna"><b>Podstawa akcyzy: cena, wartość celna, wartość rynkowa</b><span>Co wchodzi do podstawy, kurs NBP, zaokrąglenia, zaniżona cena.</span></a></li>
        <li><a href="/poradnik/akcyza-auto-z-niemiec"><b>Akcyza za auto z Niemiec 2026</b><span>Od zakupu do rejestracji: tablice wywozowe, kurs, VAT, terminy.</span></a></li>
        <li><a href="/koszt-rejestracji-auta-z-zagranicy"><b>Koszt rejestracji auta z zagranicy</b><span>Akcyza, badanie techniczne, opłaty urzędowe i OC – ile razem.</span></a></li>
      </ul>
    </article>

    <article id="faq">
      <h2>Najczęstsze pytania o akcyzę na samochód</h2>
{faq_html(FAQ)}
    </article>

    <article id="zrodla" class="small">
      <h2>Źródła i stan prawny</h2>
      <p>Stawki, terminy i zasady sprawdziliśmy w tekstach jednolitych aktów prawnych. Stan prawny na: <b>{LEGAL}</b>. Sprawdzone ustawy zmieniające ustawę o podatku akcyzowym z 2026 r. (poz. 414, 846, 1206, 1398, 1540) – żadna nie zmienia przepisów o akcyzie na samochody osobowe.</p>
      {src_list(['akcyza', 'op', 'vat', 'mf', 'puesc', 'nbp', 'rej', 'bad', 'prd'])}
    </article>
  </section>
</main>

''' + footer()
