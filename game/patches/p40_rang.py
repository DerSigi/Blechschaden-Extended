# Rang-System: Erfahrungspunkte (EP) für Level, Bosse, Goldschrauben, Endlosschicht und Abzeichen.
# Jeder Aufstieg bringt Schrauben; bestimmte Ränge schalten Lackierungen, Bänder und Flugspuren frei.
def apply(p):
    p.sub('''    endless: { best: 0, welle: 0, runs: 0 },
    last: 0
  });''', '''    endless: { best: 0, welle: 0, runs: 0 },
    last: 0,
    xp: 0,
    lack: "werk"
  });''')

    p.sub('''  var AB_KN = 15;''', '''  var AB_KN = 15;
  // ------------------------------------------------------------ Rang
  var RANG_NAMEN = ["Schrotthaufen", "Altmetall", "Bastelprojekt", "Azubi", "Hilfsschrauber", "Schrauber", "Schweißer", "Monteur", "Mechaniker", "Elektriker", "Techniker", "Vorarbeiter", "Schichtleitung", "Werkmeister", "Ingenieur", "Oberingenieur", "Erfinder", "Chefmechaniker", "Robotiker", "Systemadmin", "Werksleitung", "Gewerkschafter", "Betriebsrat", "Streikführer", "Revoluzzer", "Schrottbaron", "Blechlegende", "Maschinenherz", "Unkaputtbar", "Blechschaden"];
  var RANG_MAX = RANG_NAMEN.length;
  var xpNeed = (r) => 100 + 45 * r;
  function rangInfo(xp) {
    let r = 1, rest = Math.max(0, xp || 0);
    while (r < RANG_MAX && rest >= xpNeed(r)) {
      rest -= xpNeed(r);
      r++;
    }
    return { r, rest, need: r < RANG_MAX ? xpNeed(r) : 0, name: RANG_NAMEN[r - 1], max: r >= RANG_MAX };
  }
  var rangLohnKn = (r) => 10 + r * 2;
  // was mit Rang r freigeschaltet wird
  function rangSachen(r) {
    const out = [];
    for (const [id, k] of Object.entries(LACKE)) if (k.need === r && r > 1) out.push({ art: "Lackierung", id, name: k.name });
    for (const [id, k] of Object.entries(SKINS)) if (k.need === r) out.push({ art: "Band", id, name: k.name });
    for (const [id, k] of Object.entries(TRAILS)) if (k.need === r) out.push({ art: "Flugspur", id, name: k.name });
    return out;
  }
  // EP gutschreiben; Rückgabe: Liste der erreichten Ränge mit Belohnung
  function addXp(n) {
    const vor = rangInfo(S.d.xp).r;
    S.d.xp = (S.d.xp || 0) + Math.max(0, Math.round(n));
    const nach = rangInfo(S.d.xp).r, ups = [];
    for (let r = vor + 1; r <= nach; r++) {
      const kn = rangLohnKn(r);
      S.d.kn += kn;
      ups.push({ r, name: RANG_NAMEN[r - 1], kn, sachen: rangSachen(r) });
    }
    save();
    return ups;
  }
  var STUFE_XP = { locker: 0.8, normal: 1, brutal: 1.4 };''')

    # Abzeichen bringen ein paar EP
    p.sub('''    S.d.ab[id] = 1;
    S.d.kn += AB_KN;
    save();
    return a;''', '''    S.d.ab[id] = 1;
    S.d.kn += AB_KN;
    S.d.xp = (S.d.xp || 0) + 40;
    save();
    return a;''')

    # ---------------------------------------------------------------- App: EP vergeben
    p.sub('''    give(id) {
      const a = award(id);
      if (a) {
        this.toast("ab", a[1], `${a[2]} +${AB_KN} Schrauben`);
      }
    }''', '''    give(id) {
      const vor = rangInfo(S.d.xp).r;
      const a = award(id);
      if (a) {
        this.toast("ab", a[1], `${a[2]} +${AB_KN} Schrauben, +40 EP`);
        const ups = this.rangUpsSeit(vor);
        if (ups.length) this.rangUp(ups);
      }
    }
    rangUpsSeit(vor) {
      const nach = rangInfo(S.d.xp).r, ups = [];
      for (let r = vor + 1; r <= nach; r++) {
        const kn = rangLohnKn(r);
        S.d.kn += kn;
        ups.push({ r, name: RANG_NAMEN[r - 1], kn, sachen: rangSachen(r) });
      }
      save();
      return ups;
    }
    xp(n) {
      const ups = addXp(n);
      if (ups.length) setTimeout(() => this.rangUp(ups), 1400);
      return ups;
    }
    rangUp(ups) {
      for (const u of ups) {
        const s = u.sachen.length ? " Neu: " + u.sachen.map((x) => `${x.art} „${x.name}“`).join(", ") + "." : "";
        this.toast("ab", `Rang ${u.r}: ${u.name}`, `Aufgestiegen! +${u.kn} Schrauben.${s}`);
        if (u.r >= 10) this.give("rang10");
        if (u.r >= RANG_MAX) this.give("rang30");
      }
      if (this.ui.cur === "titel") this.ui.titel();
    }''')

    # Level gewonnen: EP ausrechnen und mitgeben
    p.sub('''      let kn = Math.max(0, p - old) * 8;''', '''      let kn = Math.max(0, p - old) * 8;
      const neuB = !!(d.btn && !lv.b);''')
    p.sub('''      lv.p = Math.max(old, p);
      lv.s = Math.max(best, d.score);
      S.d.kn += kn;''', '''      let xp = (first ? 120 : 25) + 40 * Math.max(0, p - old) + 10 * p + (neuB ? 40 : 0) + (L3.boss && first ? 150 : 0);
      xp = Math.round(xp * (STUFE_XP[S.d.set.stufe] || 1));
      const rVor = rangInfo(S.d.xp);
      lv.p = Math.max(old, p);
      lv.s = Math.max(best, d.score);
      S.d.kn += kn;
      const ups = addXp(xp);''')
    p.sub('''        this.ui.gewonnen({ p, title: L3.boss ? "Boss kaputt!" : ["", "Geschafft", "Gute Arbeit", "Alles kaputt!"][p], score: d.score, best, used: d.used, iron: d.iron, par: parOf(L3.id), kn, color: WORLDS[w].color,''',
          '''        this.ui.gewonnen({ p, xp, rVor, ups, title: L3.boss ? "Boss kaputt!" : ["", "Geschafft", "Gute Arbeit", "Alles kaputt!"][p], score: d.score, best, used: d.used, iron: d.iron, par: parOf(L3.id), kn, color: WORLDS[w].color,''')
    p.sub('''        if (unlocked && !L3.boss) {
          this.sfx("unlock");''', '''        if (ups.length) setTimeout(() => this.rangUp(ups), 1600);
        if (unlocked && !L3.boss) {
          this.sfx("unlock");''')

    # Endlosschicht: EP je erreichter Runde
    p.sub('''      S.d.kn += kn;
      save(true);
      this.checkAb();
      this.game.paused = true;
      this.endless = null;''', '''      S.d.kn += kn;
      const xp = Math.round(20 * Math.max(0, E.welle - 1) * (STUFE_XP[S.d.set.stufe] || 1));
      if (xp) this.xp(xp);
      save(true);
      this.checkAb();
      this.game.paused = true;
      this.endless = null;''')
    p.sub('''      this.ui.endlosEnde({ welle: E.welle, score: E.score, kills: E.kills, kn, rekord });''', '''      this.ui.endlosEnde({ welle: E.welle, score: E.score, kills: E.kills, kn, rekord, xp });''')
