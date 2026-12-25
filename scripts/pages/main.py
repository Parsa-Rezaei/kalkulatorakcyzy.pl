import os, re, sys
from common import *
import home, guides, pages

OUT = sys.argv[1]


def write(rel, s):
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p) or OUT, exist_ok=True)
    open(p, 'w', encoding='utf-8').write(s)
    txt = re.sub(r'<script.*?</script>|<style.*?</style>|<header.*?</header>|<footer.*?</footer>', ' ', s, flags=re.S)
    words = len(re.sub(r'<[^>]+>', ' ', txt).split())
    print(f'{rel:50s} h1={s.count("<h1")} words={words}')


calc = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'calc.html'), encoding='utf-8').read()
write('index.html', home.build(calc))
for g in guides.GUIDES:
    write(f"poradnik/{g['slug']}.html", guides.build_guide(g))
write(pages.SLUG + '.html', pages.build())

# ---------- O serwisie i kontakt ----------
crumbs = [('Strona główna', '/'), ('O serwisie i kontakt', '/kontakt')]
kontakt = head(
    title='O serwisie i kontakt – kalkulatorakcyzy.pl, reklama',
    desc='Kto prowadzi kalkulatorakcyzy.pl, skąd bierzemy stawki i kursy, jak przygotowujemy treści i jak zamówić reklamę dla branży importu aut.',
    path='/kontakt', crumbs=crumbs, kind='AboutPage') + header() + f'''<main id="tresc" class="wrap page">
  {breadcrumb_html(crumbs)}
  <h1>O serwisie i kontakt</h1>
  <p class="meta">Ostatnia aktualizacja: <time datetime="{TODAY_ISO}">{TODAY_PL}</time></p>
  <h2>Kto prowadzi serwis</h2>
  <p>Serwis {NAME} prowadzi <b>{OWNER_NAME}</b>, {OWNER_ADDR}. Kalkulator powstał, żeby osoby sprowadzające samochód do Polski mogły szybko i bez opłat sprawdzić akcyzę, kurs NBP z dnia wjazdu i terminy deklaracji AKC-U/S. Autorem treści i poradników jest właściciel serwisu.</p>
  <h2>Skąd bierzemy dane</h2>
  <ul>
    <li>stawki i zasady – z tekstu jednolitego ustawy o podatku akcyzowym (Dz.U. 2026 poz. 412, ze zm.), Ordynacji podatkowej (Dz.U. 2026 poz. 622, ze zm.) i ustawy o VAT (Dz.U. 2026 poz. 1263),</li>
    <li>kursy walut – bezpośrednio z API Narodowego Banku Polskiego (tabela A),</li>
    <li>procedurę składania deklaracji – z opisu usługi na PUESC,</li>
    <li>opłaty rejestracyjne i za badanie techniczne – z rozporządzeń Ministra Infrastruktury (Dz.U. 2025 poz. 553 i 1223).</li>
  </ul>
  <p>Stan prawny na: <b>{LEGAL}</b>.</p>
  <h2 id="zasady">Jak przygotowujemy treści</h2>
  <ul>
    <li>Każdą stawkę, termin i kwotę podajemy tylko wtedy, gdy sprawdziliśmy ją w oficjalnym źródle i wskazujemy to źródło przy tekście.</li>
    <li>Dane, których nie udało się potwierdzić w oficjalnym źródle, oznaczamy jako założenie kalkulatora albo pomijamy.</li>
    <li>Przy każdej stronie podajemy datę stanu prawnego i datę ostatniej aktualizacji; zmiany przepisów wprowadzamy po ich sprawdzeniu w tekście aktu.</li>
    <li>Błędy poprawiamy po zgłoszeniu e-mailem – napisz, jeśli coś się nie zgadza.</li>
    <li>Linki partnerskie są oznaczone słowem „Reklama” i nie wpływają na wyniki kalkulatora.</li>
  </ul>
  <h2>Zastrzeżenie</h2>
  <p><b>To nie jest porada prawna ani podatkowa.</b> Wyniki kalkulatora i treści poradników mają charakter informacyjny. Kwotę akcyzy wykazujesz sam w deklaracji, a urząd skarbowy lub celny może ją zweryfikować. W sprawach nietypowych skontaktuj się z urzędem skarbowym lub doradcą podatkowym.</p>
  <h2>Kontakt</h2>
  <div class="contact-card">
    <p class="hint">E-mail</p>
    <p class="contact-phone"><a href="mailto:{MAIL}">{MAIL}</a></p>
  </div>
  <h2 id="reklama">Reklama i współpraca</h2>
  <p>Import aut, komis, transport lawetą, agencja celna, ubezpieczenia? Pokaż swoją ofertę osobom, które właśnie sprowadzają samochód i liczą akcyzę.</p>
  <div class="contact-card">
    <p class="hint">Telefon (SMS / WhatsApp)</p>
    <p class="contact-phone">{PHONE}</p>
  </div>
  <p><a href="/">← Wróć do kalkulatora akcyzy</a></p>
</main>

''' + footer()
write('kontakt.html', kontakt)

# ---------- Polityka prywatności, cookies, regulamin ----------
crumbs = [('Strona główna', '/'), ('Polityka prywatności i cookies', '/polityka-prywatnosci')]
priv = head(
    title='Polityka prywatności i cookies oraz regulamin serwisu',
    desc='Jakie dane przetwarza kalkulatorakcyzy.pl, jak działają cookies i linki partnerskie, Twoje prawa (RODO) oraz regulamin serwisu.',
    path='/polityka-prywatnosci', crumbs=crumbs) + header() + f'''<main id="tresc" class="wrap page">
  {breadcrumb_html(crumbs)}
  <h1>Polityka prywatności, cookies i regulamin</h1>
  <p class="meta">Ostatnia aktualizacja: <time datetime="{TODAY_ISO}">{TODAY_PL}</time></p>
  <h2 id="prywatnosc">Polityka prywatności</h2>
  <ol>
    <li>Administratorem danych jest {e(OWNER_NAME)}, {e(OWNER_ADDR)}, kontakt: <a href="mailto:{MAIL}">{MAIL}</a>.</li>
<li><strong>Czat i asystent głosowy AI.</strong> Na stronie działa czat tekstowy i głosowy AiWebLifting (aiweblifting.com). Odpowiada sztuczna inteligencja, nie człowiek, i może się mylić. Skrypt czatu ładuje się z serwera aiweblifting.com, który otrzymuje techniczne dane połączenia (np. adres IP). Czat może otrzymać adres i tytuł strony, tekst widoczny na stronie (do ok. 5000 znaków) oraz to, co napiszesz lub powiesz w czacie. Formularze i kalkulatory same nie wysyłają wpisanych danych, ale dane wyświetlone na ekranie (np. w wyniku lub podglądzie dokumentu) mogą trafić do czatu – to wyjątek od zapewnień, że dane zostają tylko w przeglądarce. Mikrofon działa tylko po Twojej zgodzie w przeglądarce. Czat zapisuje ustawienia i ostatnie wiadomości w pamięci przeglądarki (localStorage), od 30 minut do ok. 14 dni. Nie podawaj w czacie numeru PESEL, danych o zdrowiu, numerów kont ani haseł. Podstawa: art. 6 ust. 1 lit. f RODO (odpowiadanie na pytania użytkowników).</li>
    <li>Kalkulator działa w Twojej przeglądarce. Wpisane kwoty, daty i numer VIN nie są wysyłane na nasz serwer. Aby pobrać kurs, przeglądarka łączy się bezpośrednio z publicznym API Narodowego Banku Polskiego (api.nbp.pl) – przekazywane są tylko kod waluty i data.</li>
    <li>Dostawca hostingu (Cloudflare) przetwarza adresy IP odwiedzających w logach technicznych w celu zapewnienia bezpieczeństwa i może zbierać anonimowe statystyki odwiedzin (Cloudflare Web Analytics), które nie używają plików cookies (art. 6 ust. 1 lit. f RODO).</li>
    <li>Po wyświetleniu wyniku kalkulacji strona wczytuje baner partnera (Rankomat) z serwera partnera – partner otrzymuje wtedy Twój adres IP i informację o wyświetleniu banera. Strona nie ładuje skryptów reklamowych.</li>
    <li>Linki partnerskie (Rankomat, Ominimo za pośrednictwem sieci Awin) przenoszą na stronę partnera dopiero po kliknięciu. Wtedy partner lub sieć afiliacyjna może zapisać własne pliki cookies, aby rozliczyć prowizję. Przed kliknięciem nie ładujemy żadnych zasobów Ominimo ani Awin. Za zakup przez taki link możemy otrzymać prowizję.</li>
    <li>Jeśli skontaktujesz się z nami (e-mail, telefon, SMS, WhatsApp), przetwarzamy Twoje dane, aby odpowiedzieć (art. 6 ust. 1 lit. f RODO) lub przygotować ofertę współpracy (art. 6 ust. 1 lit. b RODO), do zakończenia sprawy, nie dłużej niż 12 miesięcy od ostatniego kontaktu. Przy kontakcie przez WhatsApp dane przetwarza także operator tej usługi.</li>
    <li>Masz prawo do dostępu do danych, ich sprostowania, usunięcia, ograniczenia przetwarzania, przenoszenia, sprzeciwu oraz skargi do Prezesa UODO.</li>
  </ol>
  <h2 id="cookies">Pliki cookies</h2>
  <p>Serwis {NAME} <b>nie zapisuje własnych plików cookies</b> i nie używa narzędzi śledzących użytkowników. Cookies mogą zapisać serwisy partnerów po kliknięciu linku partnerskiego (patrz pkt 5 polityki prywatności). Ustawienia cookies zmienisz w swojej przeglądarce.</p>
  <h2 id="regulamin">Regulamin serwisu</h2>
  <ol>
    <li>Serwis {NAME} prowadzi {e(OWNER_NAME)}, {e(OWNER_ADDR)}, kontakt: <a href="mailto:{MAIL}">{MAIL}</a> („Usługodawca”).</li>
    <li>Usługodawca świadczy nieodpłatnie drogą elektroniczną: kalkulator akcyzy i kosztów importu samochodu, generowanie kosztorysu PDF oraz poradniki. Umowa o korzystanie z kalkulatora jest zawierana z chwilą otwarcia strony i rozwiązuje się z chwilą jej zamknięcia.</li>
    <li>Wymagania techniczne: urządzenie z dostępem do internetu i aktualna przeglądarka z włączoną obsługą JavaScript (treści i poradniki działają także bez JavaScript).</li>
    <li>Zakazane jest dostarczanie treści o charakterze bezprawnym.</li>
    <li>Wyniki kalkulatora i treści poradników mają charakter informacyjny i nie stanowią porady prawnej ani podatkowej. Kwotę podatku wykazuje podatnik w deklaracji lub zgłoszeniu celnym, a organy podatkowe i celne mogą ją zweryfikować. Usługodawca dba o aktualność stawek na dzień wskazany jako stan prawny.</li>
    <li>Usługi partnerów, do których prowadzą linki partnerskie i reklamy, świadczą te podmioty na podstawie własnych regulaminów.</li>
    <li>Reklamacje dotyczące działania serwisu można zgłaszać na adres e-mail Usługodawcy. Odpowiadamy w ciągu 14 dni.</li>
    <li>Regulamin jest dostępny nieodpłatnie na tej stronie. Zmiany publikujemy wraz z datą. Wersja z dnia {TODAY_PL} r.</li>
  </ol>
</main>

''' + footer()
write('polityka-prywatnosci.html', priv)

# ---------- 404 ----------
p404 = head(title='Nie znaleziono strony (404) – kalkulator akcyzy',
            desc='Ta strona nie istnieje albo zmieniła adres. Przejdź do kalkulatora akcyzy na samochód 2026/2027 z kursem NBP z dnia wjazdu albo do poradników.',
            path='/404', robots='noindex', nowebpage=True) + header() + '''<main id="tresc" class="wrap page">
  <h1>Nie ma takiej strony</h1>
  <p>Adres mógł się zmienić albo zawierać literówkę.</p>
  <p><a class="btn btn-primary" href="/">Przejdź do kalkulatora akcyzy</a></p>
  <ul>
    <li><a href="/poradnik/akc-us-jak-wypelnic">AKC-U/S – jak wypełnić krok po kroku</a></li>
    <li><a href="/poradnik/akcyza-hybryda-elektryk-2026">Akcyza na hybrydę i elektryka 2026</a></li>
    <li><a href="/koszt-rejestracji-auta-z-zagranicy">Koszt rejestracji auta z zagranicy</a></li>
    <li><a href="/#faq">Najczęstsze pytania o akcyzę</a></li>
  </ul>
</main>

''' + footer()
write('404.html', p404.replace('<link rel="canonical" href="https://kalkulatorakcyzy.pl/404">\n', ''))

# ---------- stała daty stanu prawnego w app.js (musi być zgodna z datą na stronach) ----------
ap = os.path.join(OUT, 'assets/app.js')
js = open(ap, encoding='utf-8').read()
js2 = re.sub(r"const LEGAL_STATE = '[^']*';", f"const LEGAL_STATE = '{LEGAL}';", js)
if js2 != js:
    open(ap, 'w', encoding='utf-8').write(js2)
print('app.js LEGAL_STATE =', LEGAL)
