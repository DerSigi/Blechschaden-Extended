#!/usr/bin/env python3
"""Baut aus der Original-Datei (GitHub: maximilianmichels8-lgtm/swag) die Webseite fuer den Container.

Das Spiel selbst bleibt unveraendert. Es kommen nur dazu: Manifest + Icons (zum Installieren auf dem Handy),
ein Service Worker (laeuft danach auch offline) und ein paar Meta-Tags fuer iOS/Android.
"""
import re
import sys
import urllib.parse
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / 'game' / 'blechschaden.html'   # erweiterte Fassung (game/build.py)
OUT = HERE / 'html'
OUT.mkdir(exist_ok=True)

html = SRC.read_text(encoding='utf-8')
assert html.count('<meta charset="utf-8">') == 1 and html.count('</body>') == 1, 'Unerwartete Struktur der Spieldatei'

# Favicon (SVG als Data-URI) als eigene Datei herausziehen: daraus entstehen die App-Icons
m = re.search(r'<link rel="icon" href="data:image/svg\+xml,([^"]+)"', html)
assert m, 'Kein Icon gefunden'
(OUT / 'icon.svg').write_text(urllib.parse.unquote(m.group(1)), encoding='utf-8')

head = '''<meta charset="utf-8">
<link rel="manifest" href="/manifest.webmanifest">
<meta name="theme-color" content="#120f26">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Blechschaden">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">'''
html = html.replace('<meta charset="utf-8">', head, 1)
html = html.replace('</body>', "<script>if ('serviceWorker' in navigator) addEventListener('load', function () { navigator.serviceWorker.register('/sw.js').catch(function () {}); });</script>\n</body>", 1)
(OUT / 'index.html').write_text(html, encoding='utf-8')

(OUT / 'manifest.webmanifest').write_text('''{
  "name": "Blechschaden",
  "short_name": "Blechschaden",
  "description": "Schrottroboter gegen den Konzern",
  "lang": "de",
  "start_url": "/",
  "scope": "/",
  "display": "fullscreen",
  "display_override": ["fullscreen", "standalone"],
  "orientation": "any",
  "background_color": "#120f26",
  "theme_color": "#120f26",
  "icons": [
    { "src": "/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any" },
    { "src": "/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any" },
    { "src": "/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable" }
  ]
}
''', encoding='utf-8')

(OUT / 'sw.js').write_text('''// Service Worker: Seite zuerst aus dem Netz (neue Versionen erscheinen sofort), bei Funkloch aus dem Cache.
const CACHE = 'blechschaden-v3';
const FILES = ['/', '/manifest.webmanifest', '/icon-192.png', '/icon-512.png', '/apple-touch-icon.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(fetch(e.request, { cache: 'no-cache' }).then(r => {
    if (r.ok) { const c = r.clone(); caches.open(CACHE).then(x => x.put(e.request, c)); }
    return r;
  }).catch(() => caches.match(e.request, { ignoreSearch: true })));   // Spielstand liegt im Browser (localStorage)
});
''', encoding='utf-8')
print('fertig:', sorted(p.name for p in OUT.iterdir()))
