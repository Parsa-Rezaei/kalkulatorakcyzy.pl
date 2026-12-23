from common import *

GUIDES = []


def guide(slug, title, desc, h1, lead, body, sources, crumb):
    GUIDES.append(dict(slug=slug, title=title, desc=desc, h1=h1, lead=lead, body=body, sources=sources, crumb=crumb))


guide('akc-us-jak-wypelnic',
      'AKC-U/S jak wypełnić i złożyć – krok po kroku 2026',
      'Jak wypełnić i złożyć AKC-U/S (AKC-US) na PUESC: termin 14 dni, zapłata akcyzy w 30 dni, podpis, PZAS. Instrukcja krok po kroku.',
      'AKC-U/S – jak wypełnić i złożyć deklarację akcyzową za samochód',
      'Deklarację składasz w ciągu <b>14 dni</b>, a akcyzę płacisz w ciągu <b>30 dni</b> od dnia powstania obowiązku podatkowego – najpóźniej w dniu rejestracji auta (art. 106 ust. 2 i 3 ustawy o podatku akcyzowym). Najszybciej zrobisz to online na PUESC, wypełniając formularz <b>AKC-US (1)</b>, który od 1 lipca 2021 r. zastąpił dawny AKC-U/S.',
      '''
      <h2>Kto składa deklarację AKC-U/S</h2>
      <p>Deklarację uproszczoną składa podatnik, który dokonał <b>nabycia wewnątrzwspólnotowego</b> samochodu osobowego niezarejestrowanego wcześniej w Polsce – czyli kupił auto w innym kraju UE (np. w Niemczech, Belgii, Holandii) i przywiózł je do Polski. Deklarację składa się także, gdy auto zostało odprawione celnie w innym kraju UE (np. w Bremerhaven) i dopiero potem przyjechało do Polski.</p>
      <p>Jeśli auto spoza UE (np. z USA) jest odprawiane celnie w Polsce, akcyzę wykazuje się w zgłoszeniu celnym – deklaracji AKC-US wtedy nie składasz.</p>

      <h2>Termin: 14 dni na deklarację i 30 dni na zapłatę</h2>
      <p>Oba terminy liczysz od dnia powstania obowiązku podatkowego (art. 101 ust. 2 ustawy o podatku akcyzowym):</p>
      <ul>
        <li>jeśli kupiłeś auto <b>przed</b> przywozem – od dnia przemieszczenia (wjazdu) auta do Polski,</li>
        <li>jeśli kupiłeś auto, które było już w Polsce – od dnia nabycia,</li>
        <li>jeśli rejestrację zgłasza osoba, która nie jest właścicielem – od dnia złożenia wniosku o rejestrację.</li>
      </ul>
      <p>Dnia, w którym nastąpiło zdarzenie, nie liczysz. Jeśli ostatni dzień terminu wypada w sobotę, niedzielę lub święto, termin mija w najbliższym dniu roboczym (art. 12 § 5 Ordynacji podatkowej). Przykład: auto wjechało 10.12.2026 r. 14. dzień to 24.12 (Wigilia, dzień wolny), potem 25–26.12 i niedziela 27.12 – deklarację złożysz więc do <b>28.12.2026 r.</b> Kalkulator na stronie głównej liczy te daty automatycznie.</p>

      <h2>Co przygotować przed wypełnieniem</h2>
      <ul>
        <li>umowę kupna lub fakturę z kwotą i walutą,</li>
        <li>datę wjazdu auta do Polski,</li>
        <li>numer VIN, markę, model i pojemność silnika (pole P.1 dowodu rejestracyjnego),</li>
        <li>kurs średni NBP z dnia wjazdu i numer tabeli (np. 241/A/NBP/2026),</li>
        <li>podstawę opodatkowania w złotych, stawkę i kwotę akcyzy – wszystko poda Ci <a href="/#kalkulator">kalkulator akcyzy</a> w sekcji „Dane do deklaracji”.</li>
      </ul>

      <h2>Jak złożyć AKC-U/S na PUESC – krok po kroku</h2>
      <ol class="steps">
        <li><b>Załóż konto na PUESC</b> (puesc.gov.pl) – wystarczy podstawowy zakres uprawnień – i zaloguj się.</li>
        <li><b>Wybierz formularz AKC-US (1)</b> i wypełnij go. Przy wielu polach jest ikona „i” z podpowiedzią. Wskaż właściwy urząd skarbowy i podaj adres e-mail – na niego przyjdzie informacja, że możesz rejestrować auto.</li>
        <li><b>Podpisz deklarację</b> jednym z czterech sposobów: profilem zaufanym, kwalifikowanym podpisem elektronicznym, podpisem weryfikowanym certyfikatem celnym albo kwotą przychodu z PIT za rok o dwa lata wcześniejszy niż rok wysyłki.</li>
        <li><b>Wyślij deklarację</b> z zakładki „Mój pulpit | Dokumenty do wysyłki” i sprawdź, czy dostałeś UPO (Urzędowe Poświadczenie Odbioru).</li>
        <li><b>Zapłać akcyzę</b> – przyciskiem „Zapłać” na PUESC (prowizja 59 gr) albo zwykłym przelewem na rachunek urzędu skarbowego.</li>
        <li><b>Odbierz potwierdzenie zapłaty (PZAS)</b> – przyjdzie e-mailem lub pojawi się w zakładce „Mój pulpit | Dokumenty”, zwykle do dwóch dni roboczych po zapłacie. Dzięki niemu zarejestrujesz auto.</li>
      </ol>
      <p>Wersja papierowa: osoba fizyczna, która nie prowadzi działalności gospodarczej, może złożyć deklarację na papierze w urzędzie skarbowym (art. 106 ust. 3e). Przedsiębiorca składa ją wyłącznie elektronicznie (art. 106 ust. 3d).</p>

      <h2>Auto zwolnione z akcyzy – co wtedy?</h2>
      <p>Samochód elektryczny lub wodorowy (art. 109a) oraz hybryda plug-in z silnikiem do 2000 cm³ (art. 163a, do 31.12.2029 r.) są zwolnione z akcyzy. Do rejestracji potrzebujesz wtedy <b>zaświadczenia o zwolnieniu</b> wydawanego przez urząd skarbowy na wniosek – z dokumentami potwierdzającymi rodzaj napędu. Szczegóły: <a href="/poradnik/akcyza-hybryda-elektryk-2026">akcyza na hybrydę i auto elektryczne</a>.</p>

      <h2>Najczęstsze błędy</h2>
      <ul>
        <li><b>Zły kurs</b> – nie kurs z dnia zakupu ani z dnia poprzedniego, tylko kurs NBP z dnia powstania obowiązku podatkowego (art. 104 ust. 12–13).</li>
        <li><b>Brak zaokrągleń</b> – podstawę i kwotę akcyzy zaokrąglasz do pełnych złotych (art. 63 § 1 Ordynacji podatkowej).</li>
        <li><b>Pojemność z ogłoszenia</b> zamiast z pola P.1 – 1998 cm³ i 2001 cm³ to stawki 3,1% i 18,6%.</li>
        <li><b>Spóźnienie</b> – jeśli przekroczysz termin, złóż deklarację i zapłać akcyzę z odsetkami jak najszybciej i skontaktuj się z urzędem skarbowym.</li>
      </ul>
''',
      ['akcyza', 'op', 'puesc'], 'AKC-U/S – jak wypełnić')

guide('akcyza-hybryda-elektryk-2026',
      'Akcyza na hybrydę i auto elektryczne 2026 – stawki',
      'Akcyza na hybrydę 2026: 1,55% do 2000 cm³, 9,3% od 2001 do 3500 cm³. Plug-in do 2000 cm³ i elektryki zwolnione. Mild hybrid i przykłady.',
      'Akcyza na hybrydę i samochód elektryczny w 2026 roku',
      'Hybryda bez ładowania z gniazdka (HEV, MHEV) z silnikiem do 2000 cm³ płaci <b>1,55%</b> akcyzy, hybryda 2001–3500 cm³ – <b>9,3%</b>, a powyżej 3500 cm³ – <b>18,6%</b>. Hybrydy plug-in do 2000 cm³ (do 31.12.2029 r.), auta elektryczne i wodorowe są <b>zwolnione</b> (art. 105, 109a i 163a ustawy o podatku akcyzowym).',
      '''
      <h2>Stawki akcyzy 2026 – pełna tabela</h2>
      <div class="card">
        <table class="tbl">
          <caption>Stawki akcyzy według napędu i pojemności silnika (art. 105, 109a, 163a)</caption>
          <thead><tr><th scope="col">Rodzaj samochodu</th><th scope="col">Pojemność silnika spalinowego</th><th scope="col" class="num">Stawka</th></tr></thead>
          <tbody>
            <tr><th scope="row">Elektryczny (BEV), wodorowy (FCEV)</th><td>–</td><td class="num">0% (art. 109a)</td></tr>
            <tr><th scope="row">Hybryda plug-in (PHEV)</th><td>do 2000 cm³</td><td class="num">0% (art. 163a)</td></tr>
            <tr><th scope="row">Hybryda bez wtyczki (HEV, MHEV)</th><td>do 2000 cm³</td><td class="num">1,55%</td></tr>
            <tr><th scope="row">Hybryda z wtyczką lub bez</th><td>2001–3500 cm³</td><td class="num">9,3%</td></tr>
            <tr><th scope="row">Spalinowy</th><td>do 2000 cm³</td><td class="num">3,1%</td></tr>
            <tr><th scope="row">Spalinowy</th><td>powyżej 2000 cm³</td><td class="num">18,6%</td></tr>
            <tr><th scope="row">Hybryda (HEV, MHEV, PHEV)</th><td>powyżej 3500 cm³</td><td class="num">18,6%</td></tr>
          </tbody>
        </table>
      </div>

      <h2>Co ustawa uznaje za hybrydę</h2>
      <p>Ustawa o podatku akcyzowym rozróżnia dwie grupy:</p>
      <ul>
        <li><b>Hybryda bez ładowania z zewnątrz</b> – „samochód o hybrydowym napędzie spalinowo-elektrycznym, w którym energia elektryczna nie jest akumulowana przez podłączenie do zewnętrznego źródła zasilania” (art. 105 pkt 1a lit. a i pkt 1b). To klasyczne hybrydy (np. Toyota Corolla Hybrid) i miękkie hybrydy (MHEV).</li>
        <li><b>Pojazd hybrydowy w rozumieniu ustawy o elektromobilności</b> (art. 2 pkt 13 ustawy z dnia 11 stycznia 2018 r. o elektromobilności i paliwach alternatywnych) – hybryda ładowana z gniazdka, czyli plug-in (PHEV).</li>
      </ul>
      <p>Dla obu grup próg wynosi 2000 cm³: poniżej niego HEV/MHEV płaci 1,55%, a PHEV jest zwolniona; w przedziale 2001–3500 cm³ obie płacą 9,3% (art. 105 pkt 1a). Hybryda z silnikiem powyżej 3500 cm³ płaci stawkę ogólną 18,6% (art. 105 pkt 1).</p>

      <h2>Miękka hybryda (MHEV) – czy płaci 1,55%?</h2>
      <p>Wątpliwości budziło, czy silnik elektryczny, który tylko wspomaga silnik spalinowy, daje napęd „spalinowo-elektryczny” w rozumieniu art. 105. Minister Finansów i Gospodarki w <b>interpretacji ogólnej nr PAD6.8101.1.2026 z 26 lutego 2026 r.</b> (Dz. Urz. MFiG 2026 poz. 19) uznał, że miękkie hybrydy mogą korzystać ze stawek 1,55% i 9,3%, bo wystarczy współdziałanie silnika spalinowego i elektrycznego – silniki nie muszą samodzielnie napędzać auta. Dokumentuj napęd (np. świadectwo zgodności COC albo dane producenta), bo urząd może poprosić o potwierdzenie</p>

      <h2>Auta elektryczne i wodorowe</h2>
      <p>Samochód elektryczny (art. 2 pkt 12 ustawy o elektromobilności) i samochód napędzany wodorem (art. 2 pkt 15) są zwolnione z akcyzy na podstawie art. 109a ustawy o podatku akcyzowym. Zwolnienie nie ma limitu pojemności ani ceny.</p>

      <h2>Jak skorzystać ze zwolnienia – zaświadczenie</h2>
      <p>Zwolnienie nie działa „samo”. Do rejestracji potrzebujesz <b>zaświadczenia stwierdzającego zwolnienie od akcyzy</b>, które wydaje naczelnik urzędu skarbowego na Twój wniosek (art. 109a ust. 2, art. 163a ust. 2). Do wniosku dołącz dokumenty potwierdzające rodzaj napędu – np. świadectwo zgodności (COC), dane producenta lub zagraniczny dowód rejestracyjny z oznaczeniem paliwa.</p>

      <h2>Przykłady obliczeń</h2>
      <ul>
        <li><b>Toyota C-HR 1.8 Hybrid (1798 cm³)</b>, podstawa 80 000 zł: 80 000 × 1,55% = <b>1240 zł</b>. Ta sama cena za auto spalinowe 1.8: 2480 zł.</li>
        <li><b>Toyota RAV4 2.5 Hybrid (2487 cm³)</b>, podstawa 106 836 zł: 106 836 × 9,3% = 9935,75 → <b>9936 zł</b>. Ta sama cena za auto spalinowe 2.5: 19 871 zł.</li>
        <li><b>BMW 330e (1998 cm³, plug-in)</b>: <b>0 zł</b> do 31.12.2029 r., po uzyskaniu zaświadczenia o zwolnieniu.</li>
        <li><b>Porsche Cayenne E-Hybrid (2995 cm³, plug-in)</b>, podstawa 300 000 zł: 300 000 × 9,3% = <b>27 900 zł</b>.</li>
      </ul>
      <p>Przelicz swoje auto w <a href="/#kalkulator">kalkulatorze akcyzy</a> – wybierz rodzaj napędu, a stawka dobierze się sama.</p>

      <h2>Do kiedy obowiązują zwolnienia?</h2>
      <p>Zwolnienie dla hybryd plug-in do 2000 cm³ obowiązuje „w okresie do dnia 31 grudnia 2029 r.” (art. 163a ust. 1). Zwolnienie dla aut elektrycznych i wodorowych wynika z art. 109a. Przed zakupem auta, które sprowadzisz po 2029 r., sprawdź aktualny tekst ustawy.</p>
''',
      ['akcyza', 'mf'], 'Akcyza na hybrydę i elektryka')

guide('podstawa-akcyzy-wartosc-celna',
      'Podstawa akcyzy za auto – cena, wartość celna, kurs NBP',
      'Co jest podstawą akcyzy za samochód: cena z umowy w UE, wartość celna z cłem przy imporcie, kurs NBP, zaokrąglenia i zaniżona cena.',
      'Podstawa akcyzy za samochód: cena, wartość celna i wartość rynkowa',
      'Przy zakupie w UE podstawą akcyzy jest <b>kwota, którą musisz zapłacić za auto</b> (art. 104 ust. 1 pkt 2 ustawy o podatku akcyzowym). Przy imporcie spoza UE – <b>wartość celna powiększona o cło</b> i koszty transportu do pierwszego miejsca przeznaczenia w Polsce (art. 104 ust. 1 pkt 3 i ust. 4). Kwotę w walucie przeliczasz po kursie średnim NBP z dnia powstania obowiązku podatkowego.',
      '''
      <h2>Zakup w UE: kwota należna za samochód</h2>
      <p>Jeśli kupujesz auto w innym kraju Unii, podstawą jest kwota z umowy lub faktury, którą jesteś obowiązany zapłacić. Koszty transportu opłacone osobno (laweta, paliwo, tablice wywozowe) nie wchodzą do tej kwoty, jeśli nie są częścią ceny auta.</p>

      <h2>Import spoza UE: wartość celna + cło</h2>
      <p>Przy imporcie z USA, Kanady czy Wielkiej Brytanii odprawianym w Polsce podstawą jest wartość celna powiększona o należne cło (art. 104 ust. 1 pkt 3). Do podstawy dolicza się też prowizję i koszty transportu oraz ubezpieczenia poniesione do <b>pierwszego miejsca przeznaczenia w Polsce</b>, jeśli nie są już w wartości celnej (art. 104 ust. 4). Wartość celna obejmuje cenę z aukcji lub faktury oraz koszty do granicy UE: opłaty aukcyjne, transport lądowy, fracht morski i ubezpieczenie.</p>
      <p>Stawka cła zależy od taryfy celnej i pochodzenia auta. Kalkulator przyjmuje 10% i pozwala wskazać 0% przy preferencji (np. dla pochodzenia preferencyjnego, z dowodem pochodzenia) – to założenie kalkulatora, które potwierdź w ISZTAR lub z agencją celną. Wartość celną przy odprawie w Polsce przelicza się po kursie celnym – kursie NBP ogłaszanym w przedostatnią środę poprzedniego miesiąca.</p>

      <h2>Odprawa w Niemczech (np. Bremerhaven)</h2>
      <p>Gdy auto z USA zostało dopuszczone do obrotu w innym kraju UE, ale nie było tam zarejestrowane, w Polsce płacisz akcyzę jak przy nabyciu wewnątrzwspólnotowym. Podstawą jest wtedy wartość celna z cłem, z prowizją oraz kosztami transportu i ubezpieczenia do miejsca, w którym auto objęto procedurą celną (art. 104 ust. 6). Transport z portu do Polski nie wchodzi do tej podstawy.</p>

      <h2>Przeliczenie waluty – kurs NBP z dnia wjazdu</h2>
      <p>Podstawę wyrażoną w walucie obcej przeliczasz po <b>bieżącym kursie średnim NBP ogłoszonym w dniu powstania obowiązku podatkowego</b> (art. 104 ust. 12). Jeśli tego dnia NBP nie ogłosił kursu – w sobotę, niedzielę lub święto – stosujesz ostatni kurs ogłoszony przed tym dniem (art. 104 ust. 13). Kurs znajdziesz w tabeli A NBP; kalkulator pobiera go automatycznie z API NBP i pokazuje numer tabeli.</p>

      <h2>Zaokrąglenia</h2>
      <p>Podstawę opodatkowania i kwotę akcyzy zaokrąglasz do pełnych złotych: końcówki poniżej 50 groszy pomijasz, a od 50 groszy podwyższasz do pełnego złotego (art. 63 § 1 Ordynacji podatkowej). Przykład: 9500 EUR × 4,4788 = 42 548,60 zł → podstawa 42 549 zł; akcyza 3,1% = 1319,02 zł → 1319 zł.</p>

      <h2>Zaniżona cena i średnia wartość rynkowa</h2>
      <p>Jeżeli podstawa bez uzasadnionej przyczyny znacznie odbiega od <b>średniej wartości rynkowej</b> auta, urząd wzywa do jej zmiany albo wyjaśnienia przyczyn (art. 104 ust. 8). Gdy nie odpowiesz lub nie wyjaśnisz różnicy, urząd sam określi podstawę (ust. 9). Jeśli podstawa ustalona z pomocą biegłego różni się od zadeklarowanej o co najmniej 33%, koszty opinii biegłego ponosisz Ty (ust. 10).</p>
      <p>Średnia wartość rynkowa to średnia cena na rynku krajowym w dniu powstania obowiązku podatkowego dla auta tej samej marki, modelu i rocznika, o zbliżonym wyposażeniu i stanie technicznym (art. 104 ust. 11). Uzasadnioną przyczyną niższej ceny może być np. uszkodzenie auta – zachowaj zdjęcia, kosztorys naprawy lub opinię rzeczoznawcy.</p>
      <p>Gdy nie da się ustalić kwoty należnej – np. przy darowiźnie auta – podstawą jest średnia wartość rynkowa pomniejszona o VAT i akcyzę (art. 104 ust. 7).</p>

      <h2>Przykład: auto z USA odprawione w Polsce</h2>
      <ul>
        <li>Cena 18 000 USD + koszty do granicy UE 2400 USD = 20 400 USD wartości celnej.</li>
        <li>Kurs celny na grudzień 2026 r.: tabela 224/A/NBP/2026 z 18.11.2026 r., 1 USD = 4,0170 zł → wartość celna 81 946,80 zł.</li>
        <li>Cło przy założeniu 10%: 8194,68 → 8195 zł.</li>
        <li>Transport z portu do miejsca przeznaczenia w Polsce: 1500 zł.</li>
        <li>Podstawa akcyzy: 81 946,80 + 8195 + 1500 = 91 641,80 → <b>91 642 zł</b>; akcyza 18,6% (silnik 3600 cm³) = <b>17 045 zł</b>.</li>
      </ul>
      <p>Policz swój przypadek w <a href="/#kalkulator">kalkulatorze akcyzy</a>.</p>
''',
      ['akcyza', 'op', 'nbp'], 'Podstawa akcyzy')

guide('akcyza-auto-z-niemiec',
      'Akcyza za auto z Niemiec 2026 – ile i jak zapłacić',
      'Akcyza za auto z Niemiec w 2026: 3,1% lub 18,6%, kurs NBP z dnia wjazdu, AKC-U/S w 14 dni, zapłata w 30 dni i przykład obliczenia.',
      'Akcyza za samochód z Niemiec w 2026 roku – krok po kroku',
      'Za używany samochód osobowy z Niemiec płacisz w Polsce akcyzę (zwykle <b>3,1%</b> przy silniku do 2000 cm³ lub <b>18,6%</b> powyżej), bez cła i zwykle bez VAT. Cenę z umowy w euro przeliczasz po kursie średnim NBP z dnia wjazdu do Polski, deklarację AKC-U/S składasz w 14 dni, a akcyzę płacisz w 30 dni.',
      '''
      <h2>1. Zakup i przywóz auta</h2>
      <p>Po zakupie w Niemczech auto przyjeżdża do Polski na lawecie albo na niemieckich tablicach wywozowych (Ausfuhrkennzeichen) z krótkoterminowym ubezpieczeniem – ich cena zależy od ubezpieczyciela. Te koszty nie wchodzą do podstawy akcyzy, jeśli płacisz je osobno.</p>

      <h2>2. Dzień powstania obowiązku podatkowego</h2>
      <p>Jeśli kupiłeś auto w Niemczech i potem przywiozłeś je do Polski, obowiązek podatkowy powstaje <b>w dniu przemieszczenia auta do Polski</b> (art. 101 ust. 2 pkt 1 ustawy o podatku akcyzowym). Od tego dnia liczysz kurs NBP i terminy. Zachowaj dowód daty przywozu, np. dokument przewozowy lawety albo paragon za paliwo.</p>

      <h2>3. Kurs NBP i podstawa</h2>
      <p>Podstawą jest kwota z umowy (art. 104 ust. 1 pkt 2). Euro przeliczasz po kursie średnim NBP z dnia wjazdu; w sobotę, niedzielę lub święto – po ostatnim kursie ogłoszonym wcześniej (art. 104 ust. 12–13). Podstawę i akcyzę zaokrąglasz do pełnych złotych.</p>

      <h2>4. Stawka</h2>
      <ul>
        <li>silnik spalinowy do 2000 cm³ – <b>3,1%</b>, powyżej 2000 cm³ – <b>18,6%</b>,</li>
        <li>hybryda bez wtyczki do 2000 cm³ – <b>1,55%</b>, hybryda 2001–3500 cm³ – <b>9,3%</b>,</li>
        <li>elektryk, auto wodorowe, plug-in do 2000 cm³ – <b>0%</b> (zaświadczenie o zwolnieniu).</li>
      </ul>
      <p>Więcej o napędach alternatywnych: <a href="/poradnik/akcyza-hybryda-elektryk-2026">akcyza na hybrydę i elektryka</a>.</p>

      <h2>5. Deklaracja i zapłata</h2>
      <p>Deklarację AKC-U/S (formularz AKC-US (1) na PUESC) składasz w ciągu <b>14 dni</b>, a akcyzę płacisz w ciągu <b>30 dni</b> od dnia wjazdu – w obu przypadkach najpóźniej w dniu rejestracji (art. 106 ust. 2 i 3). Instrukcja: <a href="/poradnik/akc-us-jak-wypelnic">AKC-U/S – jak wypełnić krok po kroku</a>.</p>

      <h2>6. VAT – zwykle nie płacisz</h2>
      <p>Przy zakupie używanego auta w Niemczech VAT w Polsce nie powstaje. Wyjątek to <b>nowy środek transportu</b>: auto z przebiegiem do 6000 km albo dostarczone do 6 miesięcy od dopuszczenia do użytku. Wtedy w Polsce płacisz VAT 23% od wewnątrzwspólnotowego nabycia, a do podstawy VAT wlicza się akcyzę.</p>

      <h2>7. Badanie techniczne i rejestracja</h2>
      <ul>
        <li>badanie techniczne: <b>149 zł</b>, z instalacją LPG/CNG <b>245 zł</b>, po wypadku dodatkowo <b>143 zł</b> (Dz.U. 2025 poz. 1223),</li>
        <li>rejestracja: dowód rejestracyjny 54 zł + tablice 80 zł + pozwolenie czasowe 13,50 zł + nalepki 12,50 zł = <b>160 zł</b>; tablice indywidualne 1000 zł (Dz.U. 2025 poz. 553),</li>
        <li>tłumaczenie przysięgłe umowy w języku niemieckim – cenę ustala tłumacz (kalkulator podpowiada kwotę przykładową),</li>
        <li>wniosek o rejestrację składasz w ciągu 30 dni od sprowadzenia auta z UE (art. 73aa ust. 1 pkt 3 Prawa o ruchu drogowym).</li>
      </ul>

      <h2>Przykład: Volkswagen Golf 1.5 TSI z Niemiec</h2>
      <ul>
        <li>Cena: 9500 EUR, wjazd w sobotę 12.12.2026 r.</li>
        <li>Kurs: tabela 241/A/NBP/2026 z piątku 11.12.2026 r., 1 EUR = 4,4788 zł.</li>
        <li>Podstawa: 42 548,60 → <b>42 549 zł</b>; akcyza 3,1% = <b>1319 zł</b>.</li>
        <li>AKC-U/S do 28.12.2026 r. (26.12 to święto, 27.12 niedziela), zapłata do 11.01.2027 r.</li>
        <li>Razem z badaniem (149 zł) i opłatami urzędowymi za rejestrację (160 zł): 1319 + 149 + 160 = <b>1628 zł</b> (bez tłumaczenia i transportu).</li>
      </ul>
      <p>Policz swoje auto w <a href="/#kalkulator">kalkulatorze akcyzy</a> – kurs NBP pobierze się sam.</p>
''',
      ['akcyza', 'op', 'vat', 'puesc', 'rej', 'bad', 'prd'], 'Akcyza za auto z Niemiec')


FAQS = {
    'akc-us-jak-wypelnic': [
        ("Ile mam czasu na złożenie AKC-U/S?", "14 dni od dnia powstania obowiązku podatkowego, najpóźniej w dniu rejestracji auta (art. 106 ust. 2 ustawy o podatku akcyzowym). Termin przypadający w sobotę lub dzień wolny przechodzi na najbliższy dzień roboczy (art. 12 § 5 Ordynacji podatkowej)."),
        ("Czy AKC-U/S to to samo co AKC-US?", "Tak. Potocznie mówi się AKC-U/S, a aktualny formularz na PUESC nazywa się AKC-US (1) i obowiązuje od 1 lipca 2021 r."),
        ("Czy mogę złożyć deklarację na papierze?", "Osoba fizyczna, która nie prowadzi działalności gospodarczej, może złożyć deklarację na papierze w urzędzie skarbowym. Przedsiębiorca składa ją wyłącznie elektronicznie (art. 106 ust. 3d–3e)."),
    ],
    'akcyza-hybryda-elektryk-2026': [
        ("Ile wynosi akcyza na hybrydę w 2026 roku?", "Hybryda bez wtyczki do 2000 cm³ – 1,55%, hybryda 2001–3500 cm³ (także plug-in) – 9,3%, powyżej 3500 cm³ – 18,6%. Hybryda plug-in do 2000 cm³ jest zwolniona do 31.12.2029 r."),
        ("Czy miękka hybryda (MHEV) ma stawkę 1,55%?", "Według interpretacji ogólnej nr PAD6.8101.1.2026 Ministra Finansów i Gospodarki tak – wystarczy, że silnik elektryczny współdziała ze spalinowym."),
        ("Czy auto elektryczne płaci akcyzę?", "Nie, samochody elektryczne i wodorowe są zwolnione (art. 109a). Do rejestracji potrzebujesz zaświadczenia o zwolnieniu z urzędu skarbowego."),
    ],
    'podstawa-akcyzy-wartosc-celna': [
        ("Od czego liczy się akcyzę przy zakupie w UE?", "Od kwoty, którą musisz zapłacić za samochód (art. 104 ust. 1 pkt 2 ustawy o podatku akcyzowym), przeliczonej po kursie średnim NBP z dnia powstania obowiązku podatkowego."),
        ("Co jeśli cena w umowie jest niska?", "Gdy bez uzasadnionej przyczyny znacznie odbiega od średniej wartości rynkowej, urząd wezwie do zmiany lub wyjaśnień, a następnie może sam określić podstawę (art. 104 ust. 8–9)."),
        ("Czy transport z portu wchodzi do podstawy akcyzy?", "Przy imporcie z odprawą w Polsce tak – koszty transportu i ubezpieczenia do pierwszego miejsca przeznaczenia w kraju (art. 104 ust. 4). Przy odprawie w innym kraju UE liczą się koszty do miejsca objęcia procedurą celną (ust. 6)."),
    ],
    'akcyza-auto-z-niemiec': [
        ("Ile wynosi akcyza za auto z Niemiec?", "3,1% przy silniku do 2000 cm³ i 18,6% powyżej, od ceny z umowy przeliczonej po kursie NBP z dnia wjazdu. Hybrydy i auta elektryczne mają inne stawki (art. 105, 109a, 163a)."),
        ("Czy płacę cło lub VAT za używane auto z Niemiec?", "Cła nie płacisz (to zakup w UE). VAT płacisz tylko za nowy środek transportu: do 6000 km albo do 6 miesięcy od dopuszczenia do użytku (art. 2 pkt 10 lit. a ustawy o VAT)."),
        ("Ile mam czasu na rejestrację auta z Niemiec?", "30 dni od sprowadzenia pojazdu do Polski (art. 73aa ust. 1 pkt 3 Prawa o ruchu drogowym). AKC-U/S składasz w 14 dni, a akcyzę płacisz w 30 dni od wjazdu."),
    ],
}


def build_guide(g):
    path = f"/poradnik/{g['slug']}"
    url = SITE + path
    crumbs = [('Strona główna', '/'), ('Poradniki', '/#poradniki'), (g['crumb'], path)]
    art = {"@type": "Article", "@id": url + "#article", "headline": g['h1'], "description": g['desc'], "inLanguage": "pl-PL",
           "datePublished": TODAY_ISO, "dateModified": TODAY_ISO, "mainEntityOfPage": {"@id": url},
           "image": SITE + "/og-image.png", "author": {"@id": ID_OWNER}, "publisher": {"@id": ID_ORG}}
    faqs = FAQS[g['slug']]
    others = ''.join(f'<li><a href="/poradnik/{o["slug"]}">{e(o["h1"])}</a></li>' for o in GUIDES if o is not g)
    return head(title=g['title'], desc=g['desc'], path=path, og_type='article', crumbs=crumbs,
                extra=[art, faq_node(url, faqs)]) + header() + f'''<main id="tresc" class="wrap page article">
  {breadcrumb_html(crumbs)}
  <h1>{e(g['h1'])}</h1>
  <p class="meta">Autor: {OWNER_NAME}, {NAME} · Stan prawny na: {LEGAL} · Ostatnia aktualizacja: <time datetime="{TODAY_ISO}">{TODAY_PL}</time></p>
  <p class="answer">{g['lead']}</p>
  <p><a class="btn btn-primary" href="/#kalkulator">Oblicz akcyzę w kalkulatorze</a></p>
{g['body']}
  <h2>Najczęstsze pytania</h2>
{faq_html(faqs)}
  <h2>Źródła</h2>
  {src_list(g['sources'])}
  <h2>Zobacz też</h2>
  <ul>{others}<li><a href="/koszt-rejestracji-auta-z-zagranicy">Koszt rejestracji auta z zagranicy</a></li><li><a href="/#faq">Najczęstsze pytania o akcyzę</a></li></ul>
  <p class="small">Poradnik ma charakter informacyjny i nie jest poradą prawną ani podatkową. <a href="/kontakt#zasady">Jak przygotowujemy treści</a>.</p>
</main>

''' + footer()
