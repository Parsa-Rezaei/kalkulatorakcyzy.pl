// Build: kompiluje CSS (Tailwind) i generuje sitemap.xml ze wszystkich indeksowalnych stron *.html.
// lastmod = data ostatniego commita pliku (git) albo data modyfikacji pliku.
import { execFileSync } from 'node:child_process';
import { readFileSync, writeFileSync, readdirSync, statSync } from 'node:fs';
import { join, relative } from 'node:path';

const ROOT = new URL('..', import.meta.url).pathname;
const SITE = 'https://kalkulatorakcyzy.pl';

execFileSync('npx', ['tailwindcss', '-i', 'src/input.css', '-o', 'assets/app.css', '--minify'], { cwd: ROOT, stdio: 'inherit' });

function htmlFiles(dir) {
  return readdirSync(dir).flatMap((f) => {
    const p = join(dir, f);
    if (f.startsWith('.') || ['node_modules', 'assets', 'src', 'tests', 'scripts'].includes(f)) return [];
    return statSync(p).isDirectory() ? htmlFiles(p) : (f.endsWith('.html') ? [p] : []);
  });
}
function lastmod(file) {
  try {
    const d = execFileSync('git', ['log', '-1', '--format=%cs', '--', file], { cwd: ROOT }).toString().trim();
    if (d && !execFileSync('git', ['status', '--porcelain', '--', file], { cwd: ROOT }).toString().trim()) return d;
  } catch (e) { /* brak gita */ }
  return new Date().toISOString().slice(0, 10);
}
const urls = htmlFiles(ROOT)
  .filter((f) => !/name="robots" content="noindex/.test(readFileSync(f, 'utf8')))
  .map((f) => {
    const rel = '/' + relative(ROOT, f).replace(/\\/g, '/');
    const loc = rel === '/index.html' ? '/' : rel.replace(/\.html$/, '');
    return { loc: SITE + loc, lastmod: lastmod(f) };
  })
  .sort((a, b) => (a.loc === SITE + '/' ? -1 : b.loc === SITE + '/' ? 1 : a.loc.localeCompare(b.loc)));

const xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
  urls.map((u) => `  <url>\n    <loc>${u.loc}</loc>\n    <lastmod>${u.lastmod}</lastmod>\n  </url>`).join('\n') + '\n</urlset>\n';
writeFileSync(join(ROOT, 'sitemap.xml'), xml);
console.log(`sitemap.xml: ${urls.length} adresów`);
