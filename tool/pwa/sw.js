// Service worker de SamaClasse (D48) : ouvre l'application sans internet.
//
// Modèle : tool/pwa/preparer_pwa.py remplace __VERSION__ et __FICHIERS__
// et écrit build/web/sw.js. Ne pas mettre ce fichier dans web/.
//
// Principes
// - Une version est gardée entière ou pas du tout : chaque fichier est comparé
//   à son empreinte. S'il manque un fichier, l'ancienne version reste.
// - Une nouvelle version attend : c'est la page (index.html) qui l'active, au
//   début d'une ouverture.
// - Rien de Supabase n'est gardé ici, sauf les images publiques des leçons.
'use strict';

const VERSION = '__VERSION__';
// Adresse -> empreinte SHA-256. « / » est la page index.html (Cloudflare
// redirige /index.html, et une réponse redirigée ne peut pas être réutilisée).
const FICHIERS = __FICHIERS__;

const PREFIXE = 'samaclasse-app-';
const CACHE = PREFIXE + VERSION;
const CACHE_SCHEMAS = 'samaclasse-schemas';
const MAX_SCHEMAS = 150;

// Le moteur existe en deux variantes ; Flutter prend « chromium » dans Chrome,
// Edge et Samsung Internet, l'autre ailleurs. On n'en garde qu'une (5 à 7 Mo
// une fois décompressée). Même test que flutter.js, sauf ImageDecoder, qui
// n'existe pas dans un service worker.
const CHROMIUM = /Chrome\/|Edg\//.test(self.navigator.userAgent)
  && typeof Intl.v8BreakIterator !== 'undefined';

function utile(adresse) {
  if (!adresse.startsWith('/canvaskit/')) return true;
  return adresse.startsWith('/canvaskit/chromium/') === CHROMIUM;
}

async function empreinte(reponse) {
  const somme = await crypto.subtle.digest('SHA-256', await reponse.arrayBuffer());
  return Array.from(new Uint8Array(somme), (o) => o.toString(16).padStart(2, '0')).join('');
}

async function conforme(reponse, attendue) {
  return !!reponse && reponse.ok && !reponse.redirected && (await empreinte(reponse.clone())) === attendue;
}

async function garder(cache, adresse, attendue) {
  // Fichier inchangé depuis la version précédente (moteur, polices) : on le
  // recopie au lieu de le retélécharger.
  const ancienne = await caches.match(adresse);
  if (await conforme(ancienne, attendue)) return cache.put(adresse, ancienne);
  // « no-cache » : le navigateur réutilise ce qu'il vient de télécharger si le
  // serveur confirme qu'il est à jour. Second essai avec une adresse unique,
  // au cas où un serveur intermédiaire garde encore l'ancien fichier.
  for (const essai of [adresse, adresse + '?v=' + attendue.slice(0, 12)]) {
    const reponse = await fetch(new Request(essai, { cache: 'no-cache', credentials: 'same-origin' }));
    if (await conforme(reponse, attendue)) return cache.put(adresse, reponse);
  }
  throw new Error('Fichier non conforme : ' + adresse);
}

self.addEventListener('install', (evenement) => {
  evenement.waitUntil((async () => {
    const cache = await caches.open(CACHE);
    try {
      await Promise.all(Object.entries(FICHIERS).filter(([a]) => utile(a)).map(([a, e]) => garder(cache, a, e)));
    } catch (erreur) {
      // Le navigateur réessaiera à une prochaine visite.
      await caches.delete(CACHE);
      throw erreur;
    }
  })());
});

self.addEventListener('activate', (evenement) => {
  evenement.waitUntil((async () => {
    for (const nom of await caches.keys()) {
      if (nom !== CACHE && nom !== CACHE_SCHEMAS) await caches.delete(nom);
    }
    // Dès la première visite, les schémas ouverts sont gardés.
    await self.clients.claim();
  })());
});

self.addEventListener('message', (evenement) => {
  if (evenement.data === 'activer') self.skipWaiting();
});

// Pages fixes : toujours lues sur le réseau, pour être à jour.
const PAGES_FIXES = ['/confidentialite', '/suppression-compte', '/site'];

self.addEventListener('fetch', (evenement) => {
  const requete = evenement.request;
  if (requete.method !== 'GET') return;
  const url = new URL(requete.url);

  if (url.origin === self.location.origin) {
    if (PAGES_FIXES.some((p) => url.pathname === p || url.pathname.startsWith(p + '/'))) return;
    // Toute adresse de l'application (/lecon/12) est la même page.
    const cle = requete.mode === 'navigate' ? '/' : url.pathname;
    if (requete.mode !== 'navigate' && !(cle in FICHIERS)) return;
    evenement.respondWith((async () => {
      const gardee = await (await caches.open(CACHE)).match(cle);
      return gardee || fetch(requete);
    })());
    return;
  }

  // Schémas des leçons : images publiques, au nom unique (jamais modifiées).
  if (url.hostname.endsWith('.supabase.co') && url.pathname.startsWith('/storage/v1/object/public/schemas/')) {
    evenement.respondWith(schema(evenement, requete));
  }
});

async function schema(evenement, requete) {
  const cache = await caches.open(CACHE_SCHEMAS);
  const gardee = await cache.match(requete.url);
  if (gardee) return gardee;
  const reponse = await fetch(requete);
  if (reponse.ok) {
    const copie = reponse.clone();
    evenement.waitUntil((async () => {
      await cache.put(requete.url, copie);
      const cles = await cache.keys(); // du plus ancien au plus récent
      for (const c of cles.slice(0, Math.max(0, cles.length - MAX_SCHEMAS))) await cache.delete(c);
    })().catch(() => {})); // plus de place : l'image s'affiche quand même
  }
  return reponse;
}
