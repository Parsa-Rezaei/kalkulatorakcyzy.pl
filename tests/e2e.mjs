// Testy E2E (Playwright, Chromium): wszystkie strony, kalkulator, PDF, linki, mobile, klawiatura, partnerzy, JSON-LD.
// Uruchom: npm test   (wymaga: npm i -D playwright  lub globalnie zainstalowanego Playwright z Chromium)
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { execFileSync } from 'node:child_process';
import { createRequire } from 'node:module';

const require = createRequire(import.meta.url);
let chromium;
try { ({ chromium } = require('playwright')); } catch { ({ chromium } = await import('playwright')); }

const ROOT = path.resolve(new URL('..', import.meta.url).pathname);
const PORT = 8899;
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'application/javascript', '.css': 'text/css', '.svg': 'image/svg+xml', '.png': 'image/png', '.txt': 'text/plain; charset=utf-8', '.xml': 'application/xml', '.webmanifest': 'application/manifest+json' };
// Kursy NBP z prawdziwych tabel (do porównania z obliczeniami ręcznymi)
const RATES = { 'EUR|2026-12-11': ['241/A/NBP/2026', 4.4788], 'EUR|2026-12-10': ['240/A/NBP/2026', 4.4515], 'USD|2026-11-18': ['224/A/NBP/2026', 4.0170], 'USD|2026-12-10': ['240/A/NBP/2026', 4.0965] };

function resolve(urlPath) {
  let p = decodeURIComponent(urlPath.split('?')[0].split('#')[0]);
  if (p.endsWith('/')) p += 'index.html';
  let f = path.join(ROOT, p);
  if (!fs.existsSync(f) && fs.existsSync(f + '.html')) f += '.html';
  return f.startsWith(ROOT) && fs.existsSync(f) && fs.statSync(f).isFile() ? f : null;
}
const server = http.createServer((req, res) => {
  const f = resolve(req.url);
  if (!f) { res.writeHead(404, { 'Content-Type': TYPES['.html'] }); return res.end(fs.readFileSync(path.join(ROOT, '404.html'))); }
  res.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(res);
});

const results = [];
const check = (name, ok, info = '') => { results.push([ok ? 'PASS' : 'FAIL', name, ok ? '' : String(info).slice(0, 300)]); };

async function newPage(b, viewport = { width: 390, height: 844 }) {
  const ctx = await b.newContext({ viewport, acceptDownloads: true });
  await ctx.addInitScript(() => {
    const T = new Date('2026-12-14T13:00:00+01:00').getTime(); const D = Date;
    class FD extends D { constructor(...a) { if (!a.length) super(T); else super(...a); } static now() { return T; } }
    window.Date = FD; window.__csp = [];
    document.addEventListener('securitypolicyviolation', (e) => window.__csp.push(e.violatedDirective + ' ' + e.blockedURI));
  });
  await ctx.route('**/*', (r) => {
    const u = r.request().url();
    if (u.startsWith(`http://127.0.0.1:${PORT}`)) return r.continue();
    if (u.startsWith('https://partner.rankomat.pl/tracking/media/')) return r.fulfill({ contentType: 'image/png', body: fs.readFileSync(path.join(ROOT, 'icon-192.png')) });
    const m = u.match(/api\.nbp\.pl\/api\/exchangerates\/rates\/a\/([a-z]{3})\/(\d{4}-\d{2}-\d{2})\//);
    if (m) {
      const k = m[1].toUpperCase() + '|' + m[2]; const hdr = { 'Access-Control-Allow-Origin': '*' };
      const day = new Date(m[2] + 'T00:00:00Z').getUTCDay();
      if (RATES[k]) return r.fulfill({ status: 200, contentType: 'application/json', headers: hdr, body: JSON.stringify({ table: 'A', code: m[1].toUpperCase(), rates: [{ no: RATES[k][0], effectiveDate: m[2], mid: RATES[k][1] }] }) });
      if (day === 0 || day === 6 || ['2026-12-24', '2026-12-25', '2026-12-26', '2026-11-11'].includes(m[2])) return r.fulfill({ status: 404, headers: hdr, body: 'Not Found' });
      return r.fulfill({ status: 200, contentType: 'application/json', headers: hdr, body: JSON.stringify({ table: 'A', code: m[1].toUpperCase(), rates: [{ no: '200/A/NBP/2026', effectiveDate: m[2], mid: 4 }] }) });
    }
    if (u === 'https://aiweblifting.com/widget.js') return r.fulfill({ status: 200, contentType: 'text/javascript', body: '' });
    return r.abort();
  });
  const page = await ctx.newPage(); const errors = [];
  page.on('pageerror', (e) => errors.push(e.message));
  page.on('console', (m) => { if (m.type() === 'error' && !/status of 404/.test(m.text())) errors.push(m.text()); });
  return { ctx, page, errors };
}
const txt = async (p, s) => (await p.locator(s).innerText()).replace(/\s/g, '');

async function setCase(p, c) {
  await p.goto(`http://127.0.0.1:${PORT}/`); await p.waitForTimeout(300);
  await p.check(`input[name=route][value=${c.route}]`, { force: true }); await p.waitForTimeout(200);
  if (c.clearance) await p.check(`input[name=clearance][value=${c.clearance}]`, { force: true });
  if (c.duty) await p.check(`input[name=duty][value=${c.duty}]`, { force: true });
  await p.selectOption('#currency', c.cur); await p.selectOption('#drive', c.drive);
  await p.fill('#price', c.price); if (c.cc != null) await p.fill('#cc', c.cc);
  if (c.tb != null) await p.fill('#transportBorder', c.tb);
  if (c.pb != null) { await p.evaluate(() => { document.querySelector('details.more').open = true; }); await p.fill('#postBorder', c.pb); }
  await p.fill('#date', c.date); await p.dispatchEvent('#date', 'change'); await p.waitForTimeout(700);
}

await new Promise((r) => server.listen(PORT, r));
const b = await chromium.launch();
try {
  // 1) Wszystkie strony: status, h1, błędy, CSP, overflow 390 px, JSON-LD
  const pages = ['/', '/kontakt', '/polityka-prywatnosci', '/poradnik/akc-us-jak-wypelnic', '/poradnik/akcyza-hybryda-elektryk-2026', '/poradnik/podstawa-akcyzy-wartosc-celna', '/poradnik/akcyza-auto-z-niemiec', '/koszt-rejestracji-auta-z-zagranicy', '/nie-ma-takiej-strony'];
  const links = new Set();
  for (const u of pages) {
    const { ctx, page, errors } = await newPage(b);
    const resp = await page.goto(`http://127.0.0.1:${PORT}${u}`); await page.waitForTimeout(400);
    const info = await page.evaluate(() => ({
      h1: document.querySelectorAll('h1').length, lang: document.documentElement.lang, w: document.documentElement.scrollWidth,
      title: document.title, desc: document.querySelector('meta[name=description]')?.content || '', canon: document.querySelector('link[rel=canonical]')?.href || '',
      ld: [...document.querySelectorAll('script[type="application/ld+json"]')].map((s) => s.textContent),
      links: [...document.querySelectorAll('a[href]')].map((a) => a.getAttribute('href')), csp: window.__csp,
    }));
    info.links.forEach((l) => links.add(JSON.stringify([u, l])));
    const is404 = u === '/nie-ma-takiej-strony';
    check(`${u} status ${is404 ? 404 : 200}`, resp.status() === (is404 ? 404 : 200), resp.status());
    check(`${u} lang=pl, jeden h1`, info.lang === 'pl' && info.h1 === 1, JSON.stringify(info));
    check(`${u} title ≤60 (${info.title.length}), meta 120–158 (${info.desc.length})`, info.title.length >= 30 && info.title.length <= 60 && info.desc.length >= 120 && info.desc.length <= 158, info.title);
    if (!is404) check(`${u} canonical absolutny https`, info.canon === 'https://kalkulatorakcyzy.pl' + u, info.canon);
    let ldOk = true; try { info.ld.forEach((s) => JSON.parse(s)); } catch (e) { ldOk = false; }
    check(`${u} JSON-LD parsuje się`, ldOk && (is404 || info.ld.length > 0));
    check(`${u} bez przewijania w poziomie (390 px)`, info.w <= 390, info.w);
    check(`${u} bez błędów konsoli i CSP`, errors.length === 0 && info.csp.length === 0, errors.concat(info.csp).join(' | '));
    await ctx.close();
  }
  // FAQ w JSON-LD = widoczne FAQ
  {
    const html = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');
    const ld = JSON.parse(html.match(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/)[1]);
    const faq = ld['@graph'].find((x) => x['@type'] === 'FAQPage').mainEntity.map((q) => q.name);
    const vis = [...html.matchAll(/<details class="faq"><summary>(.*?)<\/summary>/g)].map((m) => m[1].replace(/&quot;/g, '"').replace(/&amp;/g, '&'));
    check(`FAQ JSON-LD = widoczne FAQ (${faq.length} pytań)`, JSON.stringify(faq) === JSON.stringify(vis) && faq.length >= 8 && faq.length <= 14);
    const types = ld['@graph'].map((x) => x['@type']).join(',');
    check('JSON-LD: WebSite, Organization, WebApplication, FAQPage', ['WebSite', 'Organization', 'WebApplication', 'FAQPage'].every((t) => types.includes(t)), types);
    check('JSON-LD bez ocen i recenzji', !/aggregateRating|"review"/i.test(html));
  }
  // Spójność treści: stawki hybryd, jednoznaczna tabela, daty
  {
    const strip = (h) => h.replace(/<script[\s\S]*?<\/script>/g, '').replace(/<[^>]+>/g, ' ').replace(/&quot;/g, '"').replace(/&amp;/g, '&').replace(/\s+/g, ' ');
    const html = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');
    const intro = strip(html.match(/<section class="summary"[\s\S]*?<\/section>/)[0]);
    const faqs = [...html.matchAll(/<details class="faq"><summary>(.*?)<\/summary><p>(.*?)<\/p>/g)].map((m) => [m[1], strip(m[2])]);
    const hyb = (t) => ({ a: /HEV, MHEV\) do 2000 cm³ płacą 1,55%/.test(t), b: /2001–3500 cm³ – 9,3%/.test(t), c: /powyżej 3500 cm³ – 18,6%/.test(t) });
    const f1 = faqs.find(([q]) => /Ile wynosi akcyza/.test(q))[1], f2 = faqs.find(([q]) => /akcyza na hybrydę/i.test(q))[1];
    const f1b = faqs.find(([q]) => /Ile wynosi/.test(q))[1];
    const boxHyb = /bez wtyczki \(HEV, MHEV\), do 2000 cm³ 1,55%/.test(intro) && /także plug-in\), 2001–3500 cm³ 9,3%/.test(intro) && /Hybryda, powyżej 3500 cm³ 18,6%/.test(intro);
    check('stawki hybryd w tabeli „W skrócie” (1,55% / 9,3% / 18,6% >3500)', boxHyb, intro.slice(0, 400));
    const all = [['FAQ „Ile wynosi”', f1], ['FAQ „hybrydę”', f2]];
    all.forEach(([n, t]) => { const h = hyb(t); check(`stawki hybryd w: ${n} (1,55% / 9,3% / 18,6% >3500)`, h.a && h.b && h.c, t.slice(0, 200)); });
    check('tabela stawek: osobne wiersze „powyżej 2000 cm³” (spalinowy) i „powyżej 3500 cm³” (hybryda), bez „2000 cm³ / 3500 cm³”', /Spalinowy[^<]*<\/th><td>powyżej 2000 cm³<\/td>/.test(html) && /Hybryda \(HEV, MHEV, PHEV\)<\/th><td>powyżej 3500 cm³<\/td>/.test(html) && !/2000 cm³ \/ 3500 cm³/.test(html));
    const dates = new Set(); const files = ['index.html', 'kontakt.html', 'polityka-prywatnosci.html', '404.html', ...fs.readdirSync(path.join(ROOT, 'poradnik')).map((f) => 'poradnik/' + f)];
    let ok = true; const bad = [];
    for (const f of files) { const t = fs.readFileSync(path.join(ROOT, f), 'utf8');
      for (const m of t.matchAll(/Stan prawny na:\s*(?:<[^>]+>)?\s*(\d\d\.\d\d\.\d{4})/g)) dates.add(m[1]);
      for (const m of t.matchAll(/Ostatnia aktualizacja:\s*<time datetime="(\d{4}-\d\d-\d\d)">(\d\d\.\d\d\.\d{4})/g)) { dates.add(m[2]); const [y, mo, d] = m[1].split('-'); if (`${d}.${mo}.${y}` !== m[2]) { ok = false; bad.push(f); } }
      for (const m of t.matchAll(/"dateModified": "(\d{4}-\d\d-\d\d)"/g)) { const [y, mo, d] = m[1].split('-'); dates.add(`${d}.${mo}.${y}`); } }
    const llms = fs.readFileSync(path.join(ROOT, 'llms.txt'), 'utf8').match(/Stan prawny na: (\S+) · Ostatnia aktualizacja: (\S+)/); if (llms) { dates.add(llms[1]); dates.add(llms[2]); }
    const app = fs.readFileSync(path.join(ROOT, 'assets/app.js'), 'utf8').match(/LEGAL_STATE = '([^']+)'/)[1]; dates.add(app);
    check(`daty „Stan prawny”, „Ostatnia aktualizacja”, dateModified, llms.txt, app.js zgodne (${[...dates].join(', ')})`, ok && dates.size === 1, bad.join(',') || [...dates].join(','));
  }
  // SEO / treść / roboty / sitemap
  {
    const all = ['index.html', 'kontakt.html', 'polityka-prywatnosci.html', 'koszt-rejestracji-auta-z-zagranicy.html', ...fs.readdirSync(path.join(ROOT, 'poradnik')).map((f) => 'poradnik/' + f)];
    const html = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');
    check('tytuł strony głównej zgodny ze specyfikacją', /<title>Kalkulator akcyzy na samochód 2026\/2027 – kurs NBP i AKC-U\/S<\/title>/.test(html));
    check('H1 strony głównej zgodny ze specyfikacją', /<h1>Kalkulator akcyzy na samochód 2026\/2027 z kursem NBP z dnia wjazdu<\/h1>/.test(html));
    const box = html.match(/<section class="summary"[\s\S]*?<\/section>/)[0];
    const boxWords = box.replace(/<table[\s\S]*?<\/table>/, ' ').replace(/<[^>]+>/g, ' ').split(/\s+/).filter(Boolean).length;
    check(`„W skrócie” po stronie serwera: ≤120 słów (${boxWords}) i tabela stawek w HTML`, boxWords <= 120 && /<table class="tbl rates">/.test(box) && /18,6%/.test(box) && /1,55%/.test(box));
    let bad = [];
    for (const f of all) {
      const t = fs.readFileSync(path.join(ROOT, f), 'utf8'); const vis = t.replace(/<script[\s\S]*?<\/script>/g, '').replace(/<[^>]+>/g, ' ');
      if (/\[[A-Za-zĄĆĘŁŃÓŚŹŻąćęłńóśźż ]{3,30}\]|TWOJA-DOMENA|undefined|NaN/.test(vis)) bad.push(f + ': placeholder');
      if (/href=""|href="#"/.test(t)) bad.push(f + ': pusty href');
      if ((t.match(/<h1[ >]/g) || []).length !== 1) bad.push(f + ': H1');
      if (/aggregateRating|"review"/.test(t)) bad.push(f + ': ocena');
      if (/2026\/1455|akcyza-auto-z-usa/.test(t)) bad.push(f + ': niezweryfikowane twierdzenie UE 2026/1455');
      const ld = [...t.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)].map((m) => JSON.parse(m[1]));
      if (ld.length !== 1 || !ld[0]['@graph'].some((n) => n['@id'] === 'https://kalkulatorakcyzy.pl/#organization') || !ld[0]['@graph'].some((n) => n['@type'] === 'WebSite') || !ld[0]['@graph'].some((n) => n['@type'] === 'BreadcrumbList')) bad.push(f + ': @graph');
      if (f.startsWith('poradnik/') && !ld[0]['@graph'].some((n) => n['@type'] === 'Article')) bad.push(f + ': brak Article');
      const ids = new Set(ld[0]['@graph'].map((n) => n['@id']).filter(Boolean));
      JSON.stringify(ld[0]).replace(/"@id": ?"([^"]+)"/g, (m, id) => { if (!ids.has(id) && !/^https:\/\/kalkulatorakcyzy\.pl\/#?[a-z-]*$/.test(id) && !id.startsWith('https://kalkulatorakcyzy.pl/')) bad.push(f + ': @id ' + id); return m; });
      if (/Ostatnia aktualizacja[^<]*<time datetime="([^"]+)"/.test(t) && !t.includes(`"dateModified": "${t.match(/Ostatnia aktualizacja[^<]*<time datetime="([^"]+)"/)[1]}"`)) bad.push(f + ': dateModified != widoczna data');
    }
    check(`${all.length} stron: brak placeholderów, pustych href, 1×H1, poprawny @graph, bez ocen i bez niezweryfikowanych twierdzeń`, bad.length === 0, bad.join(' | '));
    const robots = fs.readFileSync(path.join(ROOT, 'robots.txt'), 'utf8');
    const bots = ['Googlebot', 'Bingbot', 'Applebot', 'GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-SearchBot', 'Claude-User', 'PerplexityBot', 'Perplexity-User', 'Google-Extended'];
    check('robots.txt: Allow / dla wszystkich i dla każdego bota AI/wyszukiwarki, Sitemap, bez Disallow', bots.every((b) => new RegExp(`User-agent: ${b}\\nAllow: /`).test(robots)) && /User-agent: \*\nAllow: \//.test(robots) && /Sitemap: https:\/\/kalkulatorakcyzy\.pl\/sitemap\.xml/.test(robots) && !/Disallow: \S/.test(robots), robots);
    const sm = fs.readFileSync(path.join(ROOT, 'sitemap.xml'), 'utf8'); const locs = [...sm.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1]);
    const expected = all.map((f) => 'https://kalkulatorakcyzy.pl' + (f === 'index.html' ? '/' : '/' + f.replace(/\.html$/, '')));
    check(`sitemap.xml zawiera wszystkie ${expected.length} stron z absolutnymi adresami`, expected.every((u) => locs.includes(u)) && locs.every((u) => u.startsWith('https://kalkulatorakcyzy.pl/')) && !locs.some((u) => /404/.test(u)), locs.join(','));
    const hdr = fs.readFileSync(path.join(ROOT, '_headers'), 'utf8');
    check('llms.txt: X-Robots-Tag noindex w _headers, a CSP w /* zachowany (obrazy Rankomat, analityka Cloudflare)', /\/llms\.txt\n\s+X-Robots-Tag: noindex/.test(hdr) && /img-src 'self' data: https:\/\/partner\.rankomat\.pl/.test(hdr) && /static\.cloudflareinsights\.com/.test(hdr));
    const llms = fs.readFileSync(path.join(ROOT, 'llms.txt'), 'utf8');
    check('llms.txt po polsku: stawki 3,1% / 18,6% / 1,55% / 9,3% i linki do źródeł', /3,1%/.test(llms) && /18,6%/.test(llms) && /1,55%/.test(llms) && /9,3%/.test(llms) && /isap\.sejm\.gov\.pl/.test(llms) && !/2026\/1455/.test(llms));
  }
  // 2) Linki wewnętrzne
  {
    let bad = [];
    for (const s of links) {
      const [from, l] = JSON.parse(s);
      if (/^(https?:|mailto:|sms:|tel:)/.test(l)) continue;
      const [p, hash] = l.split('#');
      const target = p === '' ? (resolve(from) ? from : '/404.html') : p;
      const f = resolve(target);
      if (!f) { bad.push(`${from} → ${l}`); continue; }
      if (hash && f.endsWith('.html') && !fs.readFileSync(f, 'utf8').includes(`id="${hash}"`)) bad.push(`${from} → ${l} (brak #${hash})`);
    }
    check(`linki wewnętrzne działają (${links.size} sprawdzonych)`, bad.length === 0, bad.join(' | '));
  }
  // 3) Kalkulator – wyniki zgodne z obliczeniami ręcznymi
  const cases = [
    ['A UE 10000 EUR 1998 cm³, sobota → kurs piątkowy', { route: 'eu', cur: 'EUR', drive: 'ice', price: '10000', cc: '1998', date: '2026-12-12' }, '1388zł', '28.12.2026'],
    ['B UE 9500 EUR 1498 cm³ (przykład 1)', { route: 'eu', cur: 'EUR', drive: 'ice', price: '9500', cc: '1498', date: '2026-12-12' }, '1319zł', '11.01.2027'],
    ['C hybryda 2487 cm³ 24000 EUR (przykład 2)', { route: 'eu', cur: 'EUR', drive: 'hev', price: '24000', cc: '2487', date: '2026-12-10' }, '9936zł', '28.12.2026'],
    ['D USA odprawa PL + transport z portu (art. 104 ust. 4)', { route: 'noneu', clearance: 'pl', duty: 'std', cur: 'USD', drive: 'ice', price: '18000', cc: '3600', tb: '2400', pb: '1500', date: '2026-12-10' }, '17045zł', null],
    ['E USA Bremerhaven PHEV 2400 cm³ cło 0%', { route: 'noneu', clearance: 'de', duty: 'us', cur: 'USD', drive: 'phev', price: '31000', cc: '2400', tb: '2000', date: '2026-12-10' }, '12572zł', '28.12.2026'],
    ['F elektryk – zwolnienie', { route: 'eu', cur: 'EUR', drive: 'bev', price: '30000', cc: null, date: '2026-12-10' }, '0zł', null],
  ];
  for (const [name, c, exp, dl] of cases) {
    const { ctx, page, errors } = await newPage(b);
    await setCase(page, c);
    const ex = await txt(page, '#resExcise'); const dls = await page.locator('#resDeadlines').innerText();
    check(`kalkulator ${name} = ${exp}`, ex === exp && (!dl || dls.includes(dl)) && errors.length === 0, `${ex} | ${dls} | ${errors}`);
    await ctx.close();
  }
  // 4) Partnerzy: Rankomat tylko po wyniku, carVertical ukryty
  {
    const { ctx, page } = await newPage(b);
    await page.goto(`http://127.0.0.1:${PORT}/`); await page.fill('#price', ''); await page.waitForTimeout(500);
    check('partnerzy ukryci bez wyniku', await page.locator('#partners').isHidden());
    await setCase(page, cases[0][1]);
    const a = await page.locator('#partners a').evaluateAll((as) => as.map((x) => ({ href: x.href, rel: x.rel, target: x.target, tag: x.innerText, img: x.querySelector('img')?.naturalWidth || 0 })));
    check('Rankomat: 1 baner po wyniku, href, rel, Reklama, obraz', a.length === 1 && a[0].href === 'https://partner.rankomat.pl/tracking/click/831e334deed6193d6366599ba245e49f' && a[0].rel === 'sponsored noopener' && a[0].target === '_blank' && /Reklama/.test(a[0].tag) && a[0].img > 0, JSON.stringify(a));
    check('carVertical ukryty (pusty url)', !(await page.content()).includes('carvertical.com'));
    await ctx.close();
  }
  // 5) PDF
  {
    const { ctx, page } = await newPage(b, { width: 1280, height: 900 });
    await setCase(page, { route: 'eu', cur: 'EUR', drive: 'ice', price: '9500', cc: '1498', date: '2026-12-12' });
    await page.evaluate(() => { document.querySelector('details.more').open = true; });
    await page.fill('#model', 'Škoda Octavia – żółć, źdźbło'); await page.waitForTimeout(300);
    const [dl] = await Promise.all([page.waitForEvent('download', { timeout: 20000 }), page.click('#pdfBtn')]);
    const out = path.join(os.tmpdir(), dl.suggestedFilename()); await dl.saveAs(out);
    const text = execFileSync('pdftotext', ['-layout', out, '-']).toString();
    const pages = Number((execFileSync('pdfinfo', [out]).toString().match(/Pages:\s+(\d+)/) || [])[1]);
    check(`PDF: nazwa ${dl.suggestedFilename()}`, dl.suggestedFilename() === 'kosztorys-akcyza-AKC-US-2026-12-12.pdf');
    check(`PDF: polskie znaki, kwoty, ${pages} str.`, /Škoda Octavia – żółć, źdźbło/.test(text) && /1319 zł/.test(text) && /42 549 zł/.test(text) && /Tabela nr 241\/A\/NBP\/2026/.test(text) && pages >= 1 && pages <= 3, text.slice(0, 300));
    const long = text.split('\n').filter((l) => l.length > 140);
    check('PDF: brak wierszy wychodzących poza stronę', long.length === 0, long[0]);
    await ctx.close();
  }
  // 6) Walidacja i klawiatura
  {
    const { ctx, page } = await newPage(b);
    await page.goto(`http://127.0.0.1:${PORT}/`); await page.waitForTimeout(300);
    await page.fill('#price', ''); await page.waitForTimeout(200);
    check('walidacja: pusta cena → komunikat', (await page.locator('#resExciseSub').innerText()).includes('Wpisz cenę'));
    await page.fill('#price', '10000'); await page.fill('#cc', ''); await page.waitForTimeout(200);
    check('walidacja: pusta pojemność → komunikat', (await page.locator('#resExciseSub').innerText()).includes('pojemność'));
    await page.evaluate(() => { document.querySelector('details.more').open = true; });
    await page.fill('#vin', 'ABC123'); await page.waitForTimeout(100);
    check('walidacja: VIN → komunikat', (await page.locator('#vinInfo').innerText()).includes('17 znaków'));
    await page.goto(`http://127.0.0.1:${PORT}/`); await page.waitForTimeout(200);
    await page.keyboard.press('Tab');
    const first = await page.evaluate(() => document.activeElement.className);
    let reached = false;
    for (let i = 0; i < 25 && !reached; i++) { await page.keyboard.press('Tab'); reached = await page.evaluate(() => document.activeElement.id === 'price'); }
    await page.keyboard.type('20000');
    check('klawiatura: link „Przejdź do treści”, Tab do pola ceny, wpisanie kwoty', first === 'skip' && reached && (await page.inputValue('#price')) === '1250020000' || (await page.inputValue('#price')).endsWith('20000'), first);
    await ctx.close();
  }
} finally {
  await b.close(); server.close();
}
console.log(results.map((r) => r.join(' | ')).join('\n'));
const fails = results.filter((r) => r[0] === 'FAIL').length;
console.log(`\nE2E: ${results.length - fails} pass, ${fails} fail`);
process.exit(fails ? 1 : 0);
