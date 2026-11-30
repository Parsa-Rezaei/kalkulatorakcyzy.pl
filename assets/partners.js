/*
 * Linki partnerskie / reklamy wyświetlane POD wynikiem kalkulacji (maksymalnie 2).
 * - url musi zaczynać się od https:// – pusty url = box się nie wyświetla.
 * - Opcjonalny banner: { img, href, width, height, alt } – wyświetla klikalny obrazek zamiast tekstu.
 *   Host obrazka musi być dopisany w img-src (Content-Security-Policy w index.html i w _headers).
 * - Linki otwierają się w nowej karcie z rel="sponsored noopener" i oznaczeniem reklamy.
 */
window.PARTNERS = [
  { id: 'carvertical', text: 'Sprawdź historię auta po VIN przed zakupem', url: '' },
  {
    id: 'oc-ac',
    text: 'Porównaj OC/AC dla sprowadzonego auta',
    url: 'https://partner.rankomat.pl/tracking/click/dc8de73014e4d2f4a646cd7af95b3252',
    banner: {
      img: 'https://partner.rankomat.pl/tracking/media/831e334deed6193d6366599ba245e49f',
      href: 'https://partner.rankomat.pl/tracking/click/831e334deed6193d6366599ba245e49f',
      width: 750,
      height: 200,
      alt: 'Porownaj ceny OC/AC w Rankomat',
    },
  },
];
