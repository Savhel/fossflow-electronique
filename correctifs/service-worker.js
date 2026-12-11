// Remplace le service worker de FossFLOW.
// L'original gardait en cache une ancienne version de l'application : après une
// reconstruction de l'image, le navigateur continuait d'afficher l'ancien pack d'icônes.
// Celui-ci se désinstalle, vide les caches et recharge les onglets ouverts.
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', (event) => {
  event.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(keys.map((k) => caches.delete(k)));
    await self.registration.unregister();
    const clients = await self.clients.matchAll({ type: 'window' });
    clients.forEach((c) => c.navigate(c.url));
  })());
});
