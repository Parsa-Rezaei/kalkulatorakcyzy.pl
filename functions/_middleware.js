// Cloudflare Pages Function: jeden kanoniczny adres – https://kalkulatorakcyzy.pl (bez www, tylko https).
const CANONICAL_HOST = 'kalkulatorakcyzy.pl';

export function canonicalRedirect(requestUrl) {
  const url = new URL(requestUrl);
  const isWww = url.hostname === 'www.' + CANONICAL_HOST;
  const isHttp = url.protocol === 'http:' && (isWww || url.hostname === CANONICAL_HOST);
  if (!isWww && !isHttp) return null;
  url.protocol = 'https:';
  url.hostname = CANONICAL_HOST;
  url.port = '';
  return url.toString();
}

export async function onRequest(context) {
  const target = canonicalRedirect(context.request.url);
  if (target) return Response.redirect(target, 301);
  return context.next();
}
