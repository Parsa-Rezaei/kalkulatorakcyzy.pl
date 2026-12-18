// Testy jednostkowe reguł obliczeń (oczekiwane wartości policzone ręcznie wg art. 104–106 ustawy
// o podatku akcyzowym, Dz.U. 2026 poz. 412, oraz art. 12 § 5 i 63 § 1 Ordynacji podatkowej).
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';

const src = readFileSync(new URL('../assets/app.js', import.meta.url), 'utf8') +
  '\n;globalThis.__t = { calculate, exciseRule, roundPLN, shiftDeadline, penultimateWednesdayPrevMonth, parseAmount, parseRate, addDays };';
const ctx = { document: { addEventListener() {} }, window: {}, console, Intl, Date, Math, URL, setTimeout, clearTimeout };
vm.createContext(ctx); vm.runInContext(src, ctx);
const T = ctx.__t;

const base = { route: 'eu', clearance: null, country: 'DE', countryName: 'Niemcy', currency: 'EUR', price: 0, transportBorder: 0,
  postBorder: 0, date: '2026-12-10', drive: 'ice', fuel: 'petrol', cc: 1998, needsEngine: true, newVehicle: false, duty: null,
  manual: true, manualRate: 1, regOn: false, regAmount: 0, customPlates: false, inspOn: false, inspAccident: false, transOn: false,
  transAmount: 0, exportPlates: 0, transportPL: 0, agency: 0, otherCosts: 0, model: '', vin: '' };
const calc = (o) => T.calculate(Object.assign({}, base, o));

test('stawki art. 105, 109a, 163a', () => {
  const r = (d, cc) => T.exciseRule(d, cc).rate;
  assert.equal(r('ice', 2000), 0.031); assert.equal(r('ice', 2001), 0.186);
  assert.equal(r('hev', 2000), 0.0155); assert.equal(r('hev', 2001), 0.093); assert.equal(r('hev', 3500), 0.093); assert.equal(r('hev', 3501), 0.186);
  assert.equal(r('phev', 2000), 0); assert.equal(r('phev', 2001), 0.093); assert.equal(r('phev', 3501), 0.186);
  assert.equal(r('bev', 0), 0); assert.equal(r('fcev', 0), 0);
});

test('zaokrąglenia art. 63 § 1 OP', () => {
  assert.equal(T.roundPLN(1317.49), 1317); assert.equal(T.roundPLN(1317.5), 1318); assert.equal(T.roundPLN(42548.6), 42549);
});

test('przykład 1: 9500 EUR × 4,4788, 1498 cm³ → 1319 zł', () => {
  const res = calc({ price: 9500, manualRate: 4.4788, cc: 1498, date: '2026-12-12' });
  assert.equal(res.base, 42549); assert.equal(res.excise, 1319);
  assert.equal(res.deadlines.decl, '2026-12-28'); assert.equal(res.deadlines.pay, '2027-01-11');
});

test('przykład 2: hybryda 2487 cm³, 24000 EUR × 4,4515 → 9936 zł', () => {
  const res = calc({ price: 24000, manualRate: 4.4515, drive: 'hev', cc: 2487 });
  assert.equal(res.base, 106836); assert.equal(res.excise, 9936);
});

test('terminy: przesunięcie z Wigilii/świąt/niedzieli (art. 12 § 5 OP)', () => {
  assert.equal(T.shiftDeadline('2026-12-24'), '2026-12-28');
  assert.equal(T.shiftDeadline('2027-01-09'), '2027-01-11');
  assert.equal(T.shiftDeadline('2026-11-11'), '2026-11-12');
});

test('kurs celny: przedostatnia środa poprzedniego miesiąca', () => {
  assert.equal(T.penultimateWednesdayPrevMonth('2026-12-10'), '2026-11-18');
  assert.equal(T.penultimateWednesdayPrevMonth('2026-10-24'), '2026-09-23');
});

test('import, odprawa w PL: art. 104 ust. 4 – transport z portu w podstawie akcyzy', () => {
  const res = calc({ route: 'noneu', clearance: 'pl', duty: 'std', currency: 'USD', price: 18000, transportBorder: 2400, postBorder: 1500,
    manualRate: 4.0170, cc: 3600 });
  assert.equal(res.duty, 8195); assert.equal(res.base, 91642); assert.equal(res.excise, 17045); assert.equal(res.vat, 24998);
});

test('import przez Bremerhaven: art. 104 ust. 6 – bez transportu z portu, EUSt 19%', () => {
  const res = calc({ route: 'noneu', clearance: 'de', duty: 'us', currency: 'USD', price: 31000, transportBorder: 2000, postBorder: 900,
    manualRate: 4.0965, drive: 'phev', cc: 2400 });
  assert.equal(res.duty, 0); assert.equal(res.base, 135185); assert.equal(res.excise, 12572); assert.equal(res.vat, 25856);
});

test('cło 0% dla USA dopiero od 1.07.2026', () => {
  const res = calc({ route: 'noneu', clearance: 'pl', duty: 'us', currency: 'USD', price: 10000, manualRate: 4, date: '2026-06-30' });
  assert.equal(res.dutyRate, 0.10);
});

test('walidacja wejścia', () => {
  assert.equal(T.parseAmount('1e400'), 0); assert.equal(T.parseAmount('-5'), 0); assert.equal(T.parseAmount('12 500,50'), 12500.5);
  assert.equal(T.parseAmount('1.234.567'), 1234567); assert.equal(T.parseAmount('999999999999'), 100000000);
  assert.equal(T.parseRate('<script>'), 0); assert.equal(T.parseRate('4,2512'), 4.2512);
  assert.match(calc({ price: 0 }).incomplete, /cenę/); assert.match(calc({ price: 1000, cc: 0 }).incomplete, /pojemność/);
});

test('przekierowanie www/http na https://kalkulatorakcyzy.pl (functions/_middleware.js)', async () => {
  const { canonicalRedirect } = await import('../functions/_middleware.js');
  assert.equal(canonicalRedirect('https://www.kalkulatorakcyzy.pl/poradnik/akc-us-jak-wypelnic?x=1'), 'https://kalkulatorakcyzy.pl/poradnik/akc-us-jak-wypelnic?x=1');
  assert.equal(canonicalRedirect('http://www.kalkulatorakcyzy.pl/'), 'https://kalkulatorakcyzy.pl/');
  assert.equal(canonicalRedirect('http://kalkulatorakcyzy.pl/kontakt'), 'https://kalkulatorakcyzy.pl/kontakt');
  assert.equal(canonicalRedirect('https://kalkulatorakcyzy.pl/'), null);
  assert.equal(canonicalRedirect('https://kalkulatorakcyzy-pl.pages.dev/'), null);
});
