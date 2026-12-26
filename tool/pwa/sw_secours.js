// Secours (D48) : retire l'ouverture sans internet de tous les appareils.
//
// Publié à la place de sw.js en lançant à la main « Site samaclasse.app » dans
// GitHub Actions, case « secours » cochée. Vide les caches de l'application,
// se désinstalle et recharge les pages, qui repassent alors par le réseau.
// Les leçons gardées et le suivi (localStorage) ne sont pas touchés.
'use strict';

self.addEventListener('install', () => self.skipWaiting());

self.addEventListener('activate', (evenement) => {
  evenement.waitUntil((async () => {
    for (const nom of await caches.keys()) {
      if (nom.startsWith('samaclasse-')) await caches.delete(nom);
    }
    await self.registration.unregister();
    for (const page of await self.clients.matchAll({ type: 'window' })) page.navigate(page.url);
  })());
});
