// Démarrage de Flutter sur le web, sans les réglages du service worker de
// Flutter : il ne sait plus que se désinstaller, et prendrait la place du
// nôtre (sw.js, D48).
{{flutter_js}}
{{flutter_build_config}}

_flutter.loader.load();
