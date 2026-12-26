"""Prépare l'ouverture sans internet du site (D48), après `flutter build web` :

  flutter build web --release --no-web-resources-cdn --dart-define-from-file=config/supabase.json
  python tool/pwa/preparer_pwa.py

Écrit build/web/sw.js à partir de tool/pwa/sw.js, avec la liste des fichiers à
garder sur l'appareil et leur empreinte. Avec --secours : écrit à la place la
version qui se retire (tool/pwa/sw_secours.js). Bibliothèque standard seulement.
"""
import hashlib
import json
import shutil
import sys
from pathlib import Path
from urllib.parse import quote

RACINE = Path(__file__).resolve().parents[2]
SITE = RACINE / 'build' / 'web'
OUTILS = RACINE / 'tool' / 'pwa'

# Ce qu'il faut pour ouvrir l'application, rien de plus : ni licences, ni
# pages fixes, ni variantes inutilisées du moteur.
A_GARDER = {
    'index.html', 'flutter_bootstrap.js', 'main.dart.js', 'manifest.json', 'favicon.png', 'icons/Icon-192.png',
    'canvaskit/canvaskit.js', 'canvaskit/canvaskit.wasm',
    'canvaskit/chromium/canvaskit.js', 'canvaskit/chromium/canvaskit.wasm',
}
# Sans eux, l'application ne s'ouvre pas : mieux vaut arrêter la publication.
INDISPENSABLES = {'/', '/flutter_bootstrap.js', '/main.dart.js',
                  '/canvaskit/canvaskit.js', '/canvaskit/canvaskit.wasm',
                  '/canvaskit/chromium/canvaskit.js', '/canvaskit/chromium/canvaskit.wasm'}


def a_garder(nom):
    return (nom in A_GARDER or nom.startswith('splash/')
            or (nom.startswith('assets/') and nom != 'assets/NOTICES' and '/licences/' not in nom))


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    if '--secours' in sys.argv[1:]:
        shutil.copyfile(OUTILS / 'sw_secours.js', SITE / 'sw.js')
        print('sw.js : version de secours, qui se retire des appareils.')
        return

    if '"useLocalCanvasKit":true' not in (SITE / 'flutter_bootstrap.js').read_text(encoding='utf-8'):
        sys.exit('Arrêt : le site doit être construit avec --no-web-resources-cdn.')

    fichiers, taille = {}, 0
    for f in SITE.rglob('*'):
        nom = f.relative_to(SITE).as_posix()
        if not f.is_file() or not a_garder(nom):
            continue
        octets = f.read_bytes()
        # Adresse telle que le navigateur la demande (espaces, accents encodés).
        fichiers['/' if nom == 'index.html' else '/' + quote(nom)] = hashlib.sha256(octets).hexdigest()
        taille += len(octets)
    manquants = INDISPENSABLES - fichiers.keys()
    if manquants:
        sys.exit('Arrêt : fichiers absents de build/web : ' + ', '.join(sorted(manquants)))

    # Ordre fixe : deux constructions identiques donnent la même version, et
    # aucun appareil ne retélécharge rien.
    liste = json.dumps(dict(sorted(fichiers.items())), indent=2, ensure_ascii=False)
    modele = (OUTILS / 'sw.js').read_text(encoding='utf-8')
    version = hashlib.sha256((modele + liste).encode()).hexdigest()[:12]
    texte = modele.replace("'__VERSION__'", f"'{version}'").replace('= __FICHIERS__', f'= {liste}')
    (SITE / 'sw.js').write_text(texte, encoding='utf-8', newline='\n')
    print(f'sw.js : version {version}, {len(fichiers)} fichiers, {taille / 1e6:.1f} Mo non compressés '
          '(les deux moteurs compris ; un appareil n’en garde qu’un).')


if __name__ == '__main__':
    main()
