/* PORTAIL — service worker : les écrans restent utilisables même sans réseau
   (le mode démonstration prend alors le relais côté données). */
const CACHE = 'portail-v1';
const A_GARDER = [
  './', 'index.html', 'partenaire.html', 'direction.html',
  'styles.css', 'api.js', 'demo.js', 'app-partenaire.js', 'app-direction.js', 'mtp2.js',
  'manifest.webmanifest', 'polices/bricolage.woff2', 'polices/manrope.woff2',
  'icones/icone-192.png', 'icones/icone-512.png', 'icones/masquable-512.png'
];

self.addEventListener('install', function (e) {
  e.waitUntil(caches.open(CACHE).then(function (c) { return c.addAll(A_GARDER); }));
  self.skipWaiting();
});
self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (cles) {
    return Promise.all(cles.filter(function (k) { return k !== CACHE; }).map(function (k) { return caches.delete(k); }));
  }));
});
self.addEventListener('fetch', function (e) {
  e.respondWith(
    caches.match(e.request).then(function (r) {
      return r || fetch(e.request).then(function (rep) {
        const copie = rep.clone();
        caches.open(CACHE).then(function (c) { c.put(e.request, copie); });
        return rep;
      }).catch(function () {
        return caches.match('index.html');
      });
    })
  );
});
