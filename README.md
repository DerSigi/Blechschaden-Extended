# Blechschaden Extended

## Zufall ∞

Im Hauptmenü oder in der Weltenleiste startet die fortlaufende Reihe sofort. Nach dem letzten Kampagnenboss geht es mit „Weiter“ ebenfalls dort weiter. Jedes Level hat eigene Roboter, Zahnräder, EP und Schrauben. „Nochmal“ wiederholt denselben Aufbau. Nach einer Niederlage ersetzt „Neu würfeln“ den Aufbau ohne Fortschrittsgewinn. Die Endlosschicht bleibt separat spielbar.

Die aktuelle Nummer und der Zufallswert werden im Browser gespeichert. Für den bisherigen Spielstand die Web-App unter derselben Adresse im selben Browser aktualisieren. Die eigenständige HTML-Datei kann einen eigenen Spielstand haben.

Nach dem Build prüft `node game/test/zufall.cjs` die Übergänge, 101 Aufbauten und drei Bot-Lösungen ohne Grafik und Ton.


Erweiterte Fassung des Browserspiels **Blechschaden – Schrottroboter gegen den Konzern**
(Original: [maximilianmichels8-lgtm/swag](https://github.com/maximilianmichels8-lgtm/swag), mit Erlaubnis des Autors verwendet).
Läuft komplett offline in einer HTML-Datei und lässt sich als App auf dem Handy installieren.

## Was neu ist

- **24 neue Level in 3 neuen Welten** (Logistikzentrum, Forschungslabor, Konzernzentrale), je 8 Level, mit drei neuen Bossen. Insgesamt 66 Level.
- **4 neue Roboter:** Magnus (Magnet), Kurve (Bumerang), Lux (Laser), Nullpunkt (schwarzes Loch).
- **Lackierungen:** 13 Farbvarianten für alle Roboter, **11 neue Bänder** für die Schleuder, **6 neue Flugspuren**.
- **Rang-System:** 30 Ränge mit Erfahrungspunkten (EP). Aufstiege bringen Schrauben und schalten Skins frei.
- 9 neue Abzeichen, Siegesszenen nach den neuen Bossen.

Der Spielstand liegt im Browser (localStorage), der alte Spielstand bleibt erhalten.

## Aufbau

```
game/original.html    Original-Spiel (unverändert)
game/patches/*.py     alle Erweiterungen, je ein Patch pro Thema
game/build.py         original.html + patches -> game/blechschaden.html
game/test/            Testbot: prüft Level auf Stabilität und Lösbarkeit
prepare.py            macht aus der Spieldatei die installierbare Web-App (Manifest, Icons, Service Worker)
Dockerfile, nginx.conf, docker-compose.yml   Container (nginx), nur lokal auf Port 8090
html/                 fertige Web-App
```

Die Patches ersetzen nur exakt gefundene Textstellen und brechen sonst ab. So lässt sich nachvollziehen, was am Original geändert wurde, und eine neue Version des Originals kann erneut erweitert werden.

## Selbst bauen und starten

```bash
python3 game/build.py        # erzeugt game/blechschaden.html
python3 prepare.py           # erzeugt html/ (Web-App)
docker compose up -d --build # nginx auf 127.0.0.1:8090
```

Für den Zugriff vom Handy z. B. per Tailscale Serve: `tailscale serve --bg --https=8446 http://127.0.0.1:8090`.
Die Icons werden mit `make-icons.mjs` (Puppeteer/Chromium) aus dem Favicon des Spiels erzeugt.

## Testbot

Mit `?test=1` in der Adresse stellt das Spiel intern `window.__bs` bereit. `game/test/bot.js` löst damit jedes Level per
Simulation (gierige Suche über Winkel, Stärke und Zeitpunkt der Fähigkeit). Alle 66 Level sind lösbar.

## Lizenz und Herkunft

Das Spiel selbst gehört seinem Autor (siehe Original-Repo). Eingebaut sind
[planck.js](https://github.com/piqnt/planck) (MIT, Erin Catto, Ali Shakiba) und die Schriften Rubik Glitch, Saira Stencil One
und Chakra Petch (SIL Open Font License 1.1). Die Lizenztexte stehen im Kopf von `game/original.html`.
Eine eigene Lizenz für die Erweiterungen ist bewusst nicht festgelegt: Nutzung und Weitergabe bitte mit dem Autor des Spiels abstimmen.
