"""Fortlaufende Zufallslevel mit den Regeln der Kampagne."""
def apply(p):
    p.before('</style>', '''
.tmenu .zufallswahl .taste { min-width: 0; font-size: clamp(14px, 2.45vw, 20px); padding-inline: 3px; }
.tmenu .zufallswahl .minze { flex: 1.55; }
@media (orientation: portrait) { .tmenu .zufallswahl .taste { font-size: clamp(14px, 4.5vw, 20px); } }
.reihe.eng:has(.neuWurf) { flex-wrap: wrap; }
''')
    p.before('    endless: { best: 0, welle: 0, runs: 0 },',
             '    zufall: { nr: 1, seed: null },\n')
    p.before('  // src/main.js', '''  // Der Seed bleibt bei Neustart und Neuladen gleich. Für den Spielstand
  // genügen die nächste Nummer und ein Seed, unabhängig von der Spieldauer.
  function zufallsLevel(seed, nr, stufe) {
    const R = rng(seed ^ Math.imul(nr, 0x9e3779b1));
    const w = Math.floor(R() * WORLDS.length);
    const level = genLevel(seed, nr);
    const boss = level.m.some(m => MOTHS[m.t].boss);
    const par = Math.min(6, Math.ceil(level.m.length * 0.65) + Number(boss));
    const pool = Object.keys(SOCK_KEY);
    level.socks = [pick(R, "RSLG"), pick(R, "XZMF")];
    while (level.socks.length < par + 2) level.socks.push(pick(R, pool));
    level.slip = w === 5;
    return { id: "zufall", n: "Zufall " + nr, nr, w, boss, par,
             level: mitStufe(level, stufe) };
  }

''')
    p.sub('mitStufe, genLevel, rate,', 'mitStufe, genLevel, zufallsLevel, rate,')
    p.sub('          this.b("Endlosschicht", "minze", () => A2.endlessIntro()),',
          '''          h("div", { class: "zwei zufallswahl" },
            this.b("Zufall ∞", "lila", () => A2.zufall()),
            this.b("Endlosschicht", "minze", () => A2.endlessIntro())),''')
    p.sub('}))\n      ));\n      const an = $(".welt.an");',
          '''}), h("button", { class: "welt", type: "button", style: "--w:#33e1ff",
          on: { click: () => A2.zufall() } }, h("b", {}, "Zufall ∞"),
          h("small", {}, "Level " + S.d.zufall.nr)))
      ));
      const an = $(".welt.an");''')
    p.sub('    startLevel(w, i, short) {\n      const L3 = LEVELS[w][i], b = buildLevel(w, i, S.d.set.stufe), d = S.d.lv[L3.id] || {};',
          '''    zufall() {
      const z = S.d.zufall;
      if (z.seed == null) {
        z.seed = Math.floor(Math.random() * 4294967296);
        save(true);
      }
      const level = zufallsLevel(z.seed, z.nr, S.d.set.stufe);
      this.tries.zufall = 0;
      this.startLevel(level.w, -1, false, level);
    }
    startLevel(w, i, short, random = null) {
      this.random = random;
      const L3 = random || LEVELS[w][i];
      const b = random ? random.level : buildLevel(w, i, S.d.set.stufe);
      const d = random ? (random.best ||= {}) : S.d.lv[L3.id] || {};
      if (random) PAR.zufall = random.par;''')
    p.sub('      S.d.last = w;\n      this.applySet();', '      if (!random) S.d.last = w;\n      this.applySet();')
    p.sub('this.ui.spielHud(`${i + 1}. ${L3.n}`', 'this.ui.spielHud(random ? L3.n : `${i + 1}. ${L3.n}`')
    p.sub(' : LEVELS[this.w][this.i].n', ' : (this.random || LEVELS[this.w][this.i]).n')
    p.sub('this.startLevel(this.w, this.i, true);', 'this.startLevel(this.w, this.i, true, this.random);')
    p.sub('      this.leine(this.w);', '      this.leine(this.random ? S.d.last : this.w);')
    p.before('      this.menu("leine", w);', '      this.random = null;\n')
    p.before('      this.menu("titel");', '      this.random = null;\n')
    p.sub('L3 = LEVELS[w][i], lv = S.d.lv[L3.id]', 'L3 = this.random || LEVELS[w][i], lv = this.random ? L3.best : S.d.lv[L3.id]')
    p.before('      this.tries[L3.id] = 0;', '''      if (this.random && first) S.d.zufall.nr++;
''')
    p.sub('      if (L3.boss) {\n        this.give', '      if (!this.random && L3.boss) {\n        this.give')
    p.sub('const unlocked = w < WORLDS.length', 'const unlocked = !this.random && w < WORLDS.length')
    p.sub('const go = () => n ? this.startLevel', 'const go = () => this.random ? this.zufall() : n ? this.startLevel')
    p.sub('st = L3.boss && first ?', 'st = !this.random && L3.boss && first ?')
    p.sub('next: !!n || !!st', 'next: !!this.random || !!n || !!st || finale')
    p.before('      const go = () => this.random', '''      const finale = !this.random && w === LEVELS.length - 1 && i === LEVELS[w].length - 1;
''')
    p.sub('onNext: () => st ? this.story(st, () => n ? this.leineThen(n) : this.leine(w)) : go()',
          'onNext: () => st ? this.story(st, () => finale ? this.zufall() : n ? this.leineThen(n) : this.leine(w)) : finale ? this.zufall() : go()')
    p.sub('L3 = LEVELS[w][i], t2 = this.tries', 'L3 = this.random || LEVELS[w][i], t2 = this.tries')
    p.before('      const nx = i + 1 < LEVELS[w].length', '''      if (this.random) {
        const current = this.random;
        setTimeout(() => {
          if (this.mode !== "spiel" || this.random !== current || this.game.phase !== "lost") return;
          if (current.best.p) {
            this.ui.verloren({ left: d.left, tip: "Schon geschafft. Über die Auswahl geht es zum nächsten Level." });
            return;
          }
          this.ui.verloren({ left: d.left, reroll: true,
            tip: "Nochmal behält den Aufbau. Neu würfeln ersetzt nur dieses Level.",
            skip: () => {
              S.d.zufall.seed = (S.d.zufall.seed + 1) >>> 0;
              save(true);
              this.zufall();
            } });
        }, 450);
        return;
      }
''')
    p.sub('"Überspringen", "", () => o.skip()', '"Überspringen", o.reroll ? "neuWurf" : "", () => o.skip()')
    p.sub('o.skip ? this.b("Überspringen"', 'o.skip ? this.b(o.reroll ? "Neu würfeln" : "Überspringen"')

