# Drei neue Welten. Neue Welten nutzen die Kulisse (th) einer vorhandenen Welt; alle festen
# "6 Welten"-Stellen werden auf WORLDS.length umgestellt.
def apply(p):
    p.sub('''    { id: "chef", name: "Chefetage", color: "#e0304a" }
  ];''', '''    { id: "chef", name: "Chefetage", color: "#e0304a" },
    { id: "logistik", th: "lager", name: "Logistikzentrum", color: "#ff6a3d" },
    { id: "labor", th: "server", name: "Forschungslabor", color: "#18c8b4" },
    { id: "zentrale", th: "dach", name: "Konzernzentrale", color: "#a35cff" }
  ];
  var thOf = (w) => WORLDS[w] ? WORLDS[w].th || WORLDS[w].id : "schrott";''')

    # Kulisse/Musik über die Theme-Zuordnung
    p.sub('this.game.load(b, WORLDS[w].id, { short,', 'this.game.load(b, thOf(w), { short,')
    p.sub('this.sound.music(L3.boss ? "boss" : WORLDS[w].id);', 'this.sound.music(L3.boss ? "boss" : thOf(w));')
    p.sub('const th = WORLDS[this.w].id, key = th + this.c.width', 'const th = thOf(this.w), key = th + this.c.width')

    # letzte Welt nicht mehr fest "Welt 6"
    p.sub('openBefore = w < 5 && worldOpen(w + 1);', 'openBefore = w < WORLDS.length - 1 && worldOpen(w + 1);')
    p.sub('const unlocked = w < 5 && !openBefore && worldOpen(w + 1), n = i + 1 < LEVELS[w].length ? [w, i + 1] : w < 5 && worldOpen(w + 1) ? [w + 1, 0] : null;',
          'const unlocked = w < WORLDS.length - 1 && !openBefore && worldOpen(w + 1), n = i + 1 < LEVELS[w].length ? [w, i + 1] : w < WORLDS.length - 1 && worldOpen(w + 1) ? [w + 1, 0] : null;')
    p.sub('if (w >= 0 && w < 6 && worldOpen(w)) {', 'if (w >= 0 && w < WORLDS.length && worldOpen(w)) {')

    # Geschichte nach einem Boss: fehlende Einträge einfach überspringen
    p.sub('''    story(id, cb) {
      const P2 = STORY[id];''', '''    story(id, cb) {
      const P2 = STORY[id];
      if (!P2 || !P2.length) return cb();''')

    # Bossbild auf dem Monitor der Levelauswahl: aus dem Level statt fest je Welt
    p.sub('const t2 = { 1: "berta", 2: "baron", 3: "mix", 4: "blechmotte", 5: "dok", 6: "mottilda" }[L3.w + 1];',
          'const t2 = L3.bp || { 1: "berta", 2: "baron", 3: "mix", 4: "blechmotte", 5: "dok", 6: "mottilda" }[L3.w + 1] || "berta";')

    # Weltenleiste auf schmalen Bildschirmen waagerecht scrollbar statt mehrzeilig
    p.sub('.welten { display: flex; gap: 9px; justify-content: center; flex: none; margin-top: 6px; flex-wrap: wrap; }',
          '.welten { display: flex; gap: 9px; justify-content: center; flex: none; margin-top: 6px; flex-wrap: wrap; }\n@media (max-width: 1100px) { .welten { flex-wrap: nowrap; justify-content: flex-start; overflow-x: auto; padding: 4px 8px 8px; scrollbar-width: thin; -webkit-overflow-scrolling: touch; } .welt { flex: none; } }')

    # aktive Welt in der scrollbaren Leiste sichtbar machen
    p.sub('''h("small", {}, o ? `${worldDone(k)} von ${LEVELS[k].length}` : "gesperrt"));
        }))
      ));
    }''', '''h("small", {}, o ? `${worldDone(k)} von ${LEVELS[k].length}` : "gesperrt"));
        }))
      ));
      const an = $(".welt.an");
      if (an && an.scrollIntoView) an.scrollIntoView({ block: "nearest", inline: "center" });
    }''')
