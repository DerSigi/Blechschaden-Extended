# Oberfläche: Rang-Plakette, EP im Siegbildschirm, Werkstatt-Reiter „Lackierung“, Rang-freigeschaltete
# Bänder/Spuren, Personalakte-Reiter „Rang“, EP in der Endlosschicht, dazu CSS.
def apply(p):
    # ---------------------------------------------------------------- Plakette
    p.sub('''    konto() {
      return h("span", { class: "konto", title: "Schrauben" }, knopfPic(28), h("span", { id: "kn" }, String(S.d.kn)));
    }''', '''    konto() {
      return h("span", { class: "konto", title: "Schrauben" }, knopfPic(28), h("span", { id: "kn" }, String(S.d.kn)));
    }
    rangPlakette(klein) {
      const R = rangInfo(S.d.xp), pc = R.max ? 100 : Math.round(R.rest / R.need * 100);
      return h("button", { class: "rang" + (klein ? " kl" : ""), type: "button", title: R.max ? "Höchster Rang" : `Rang ${R.r}: ${R.rest} von ${R.need} EP bis Rang ${R.r + 1}`, "aria-label": `Rang ${R.r}, ${R.name}`, on: { click: () => {
        this.app.sfx("click");
        this.app.album("rang");
      } } }, h("b", {}, String(R.r)), h("span", {}, h("em", {}, R.name), h("i", {}, h("u", { style: `width:${pc}%` }))));
    }''')
    p.sub('''          { class: "tmenu", "aria-label": "Hauptmenü" },''', '''          { class: "tmenu", "aria-label": "Hauptmenü" },
          this.rangPlakette(),''')
    # Levelauswahl: kleine Plakette neben dem Konto
    p.sub('''h("span", { class: "konto kl", title: "Goldschrauben" }, knopfPic(28, "#ffd21f"), `${golds(w)} / ${LEVELS[w].length}`), this.konto())''',
          '''h("span", { class: "konto kl", title: "Goldschrauben" }, knopfPic(28, "#ffd21f"), `${golds(w)} / ${LEVELS[w].length}`), this.rangPlakette(true), this.konto())''')

    # ---------------------------------------------------------------- Siegbildschirm: EP
    p.sub('''h("span", {}, "Roboter verbraucht"), h("b", {}, String(o.used)), h("span", {}, "Schrauben"), h("b", {}, "+" + o.kn)),''',
          '''h("span", {}, "Roboter verbraucht"), h("b", {}, String(o.used)), h("span", {}, "Schrauben"), h("b", {}, "+" + o.kn)),
        o.xp ? this.epLeiste(o.xp, o.rVor, o.ups) : null,''')
    p.sub('''    neuigkeiten() {''', '''    epLeiste(xp, vor, ups) {
      const R = rangInfo(S.d.xp), auf = ups && ups.length, w0 = vor.max ? 100 : Math.round(vor.rest / vor.need * 100), w1 = auf ? 100 : R.max ? 100 : Math.round(R.rest / R.need * 100);
      const bar = h("u", { style: `width:${w0}%` }), el = h("div", { class: "ep" + (auf ? " auf" : "") }, h("b", {}, `+${xp} EP`), h("i", {}, bar), h("small", {}, auf ? `Aufgestiegen: Rang ${R.r} „${R.name}“` : `Rang ${R.r} · ${R.name}`));
      setTimeout(() => {
        bar.style.width = w1 + "%";
      }, 350);
      return el;
    }
    neuigkeiten() {''')
    p.sub('''h("span", {}, "Gegner erwischt"), h("b", {}, String(o.kills)), h("span", {}, "Schrauben"), h("b", {}, "+" + o.kn)),''',
          '''h("span", {}, "Gegner erwischt"), h("b", {}, String(o.kills)), h("span", {}, "Schrauben"), h("b", {}, "+" + o.kn), h("span", {}, "Erfahrung"), h("b", {}, "+" + (o.xp || 0) + " EP")),''')

    # ---------------------------------------------------------------- Werkstatt
    p.sub('''      this.ui.shop("hosen");''', '''      this.ui.shop("lack");''')
    p.sub('''      if (tab === "hosen") list = Object.entries(SKINS).map(([id, k]) => {
        const own = d.own.includes(id), an = d.skin === id;''', '''      const RR = rangInfo(S.d.xp).r;
      const gesperrt = (k) => this.b(`ab Rang ${k.need}`, "klein", () => {
        A2.sfx("nope");
        A2.toast(null, `${k.name}: noch gesperrt`, `Gibt es ab Rang ${k.need}. EP bringen Level, Zahnräder, Bosse, Goldschrauben, Abzeichen und die Endlosschicht.`);
      });
      if (tab === "lack") list = Object.entries(LACKE).map(([id, k]) => {
        const frei = RR >= k.need, an = (d.lack || "werk") === id;
        return h("div", { class: "ware" + (an ? " an" : "") + (frei ? "" : " zu") }, cv(176, 112, (g, dd) => {
          const alt = LACK.id;
          LACK.id = id;
          ["sprinti", "ringo", "oma"].forEach((t2, i) => at(g, -56 + i * 56, i === 1 ? 2 : 12, i === 1 ? 27 : 21, 0, (g2) => drawSock(g2, t2, { mood: "happy", px: 0.4, t: 1 + i }, (i === 1 ? 54 : 42) * dd)));
          LACK.id = alt;
        }, "bild"), h("h3", {}, k.name), h("p", {}, k.info), an ? this.b("Aktiv", "minze klein", () => {
        }, { disabled: true }) : frei ? this.b("Lackieren", "weiss klein", () => {
          d.lack = id;
          save();
          A2.applySet();
          this.shop(tab);
        }) : gesperrt(k));
      });
      if (tab === "hosen") list = Object.entries(SKINS).map(([id, k]) => {
        const own = d.own.includes(id) || k.need && RR >= k.need, an = d.skin === id;''')
    p.sub('''own ? this.b("Einbauen", "weiss klein", () => {
          d.skin = id;
          save();
          this.shop(tab);
        }) : this.b(price(k.cost), "klein", () => kauf(k.cost, () => {''', '''own ? this.b("Einbauen", "weiss klein", () => {
          if (!d.own.includes(id)) d.own.push(id);
          d.skin = id;
          save();
          this.shop(tab);
        }) : k.need ? gesperrt(k) : this.b(price(k.cost), "klein", () => kauf(k.cost, () => {''')
    p.sub('''      if (tab === "spuren") list = Object.entries(TRAILS).map(([id, k]) => {
        const own = d.trails.includes(id), an = d.trail === id;''', '''      if (tab === "spuren") list = Object.entries(TRAILS).map(([id, k]) => {
        const own = d.trails.includes(id) || k.need && RR >= k.need, an = d.trail === id;''')
    p.sub('''own ? this.b("Benutzen", "weiss klein", () => {
          d.trail = id;
          save();
          this.shop(tab);
        }) : this.b(price(k.cost), "klein", () => kauf(k.cost, () => {''', '''own ? this.b("Benutzen", "weiss klein", () => {
          if (!d.trails.includes(id)) d.trails.push(id);
          d.trail = id;
          save();
          this.shop(tab);
        }) : k.need ? gesperrt(k) : this.b(price(k.cost), "klein", () => kauf(k.cost, () => {''')
    p.sub('''        h("div", { class: "reiter" }, [["hosen", "Bänder"], ["spuren", "Flugspuren"], ["helfer", "Hilfsmittel"]].map(''',
          '''        h("div", { class: "reiter" }, [["lack", "Lackierung"], ["hosen", "Bänder"], ["spuren", "Flugspuren"], ["helfer", "Hilfsmittel"]].map(''')
    p.sub('''        h("div", { class: "kopf" }, this.k("zur", "Zurück", () => A2.back()), h("h2", {}, "Werkstatt"), h("div", { class: "rechts" }, this.konto())),''',
          '''        h("div", { class: "kopf" }, this.k("zur", "Zurück", () => A2.back()), h("h2", {}, "Werkstatt"), h("div", { class: "rechts" }, this.rangPlakette(true), this.konto())),''')

    # ---------------------------------------------------------------- Personalakte: Reiter „Rang“
    p.sub('''    album() {
      this.menu("album", 2);
      this.ui.album();''', '''    album(tab) {
      this.menu("album", 2);
      this.ui.album(tab);''')
    p.sub('''      if (tab === "abzeichen") body = h("div", { class: "abz" }, AB.map(''', '''      if (tab === "rang") {
        const R = rangInfo(S.d.xp);
        body = h("div", { class: "leiter" }, h("div", { class: "rangkopf" }, this.rangPlakette(), h("p", {}, R.max ? "Höchster Rang erreicht. Mehr Blechschaden geht nicht." : `Noch ${R.need - R.rest} EP bis Rang ${R.r + 1} („${RANG_NAMEN[R.r]}“).`), h("p", { class: "klein" }, "EP gibt es für jedes geschaffte Level (beim ersten Mal mehr), für neue Zahnräder, Goldschrauben, Bosse, Abzeichen und die Endlosschicht. Auf „brutal“ gibt es 40 % mehr. Jeder Aufstieg bringt Schrauben, viele Ränge schalten Lackierungen, Bänder und Flugspuren frei.")), RANG_NAMEN.map((n, i) => {
          const r = i + 1, s = rangSachen(r);
          return h("div", { class: "stufe" + (r <= R.r ? " ok" : "") + (r === R.r ? " jetzt" : "") }, h("b", {}, String(r)), h("span", {}, h("strong", {}, n), h("small", {}, r === 1 ? "Startrang" : [`+${rangLohnKn(r)} Schrauben`, ...s.map((x) => `${x.art} „${x.name}“`)].join(" · "))));
        }));
      }
      if (tab === "abzeichen") body = h("div", { class: "abz" }, AB.map(''')
    p.sub('''[["socken", "Roboter"], ["motten", "Belegschaft"], ["abzeichen", `Abzeichen (${Object.keys(d.ab).length} von ${AB.length})`]]''',
          '''[["socken", "Roboter"], ["motten", "Belegschaft"], ["rang", "Rang"], ["abzeichen", `Abzeichen (${Object.keys(d.ab).length} von ${AB.length})`]]''')

    # ---------------------------------------------------------------- CSS
    p.sub('''.konto canvas, .konto svg { width: 26px; height: 26px; }''', '''.konto canvas, .konto svg { width: 26px; height: 26px; }
.rang { display: inline-flex; align-items: center; gap: 9px; padding: 4px 12px 5px 5px; border: 4px solid var(--tinte); border-radius: 13px; background: var(--platte); color: #fff; cursor: pointer; text-align: left; box-shadow: 0 4px 0 rgba(8, 4, 30, .55); }
.rang > b { display: grid; place-items: center; min-width: 38px; height: 38px; padding: 0 6px; border: 3px solid var(--tinte); border-radius: 10px; background: linear-gradient(180deg, #ffe14d, #ff9a1f); color: var(--tinte); font: 900 22px/1 var(--dick); }
.rang > span { display: flex; flex-direction: column; gap: 4px; min-width: 120px; } .rang em { font: 900 16px/1.05 var(--dick); font-style: normal; white-space: nowrap; }
.rang i { display: block; height: 9px; border: 2px solid var(--tinte); border-radius: 6px; background: #1b1840; overflow: hidden; } .rang u { display: block; height: 100%; background: linear-gradient(90deg, #33e1ff, #8dff5a); text-decoration: none; }
.tmenu .rang { width: 100%; justify-content: flex-start; } .tmenu .rang > span { flex: 1; }
.rang.kl { padding: 2px 9px 3px 3px; gap: 6px; border-width: 3px; box-shadow: none; } .rang.kl > b { min-width: 30px; height: 30px; font-size: 18px; } .rang.kl > span { min-width: 70px; } .rang.kl em { font-size: 12px; }
.ep { display: flex; flex-direction: column; align-items: center; gap: 5px; margin: 12px auto 0; width: min(320px, 100%); } .ep > b { font: 900 22px/1 var(--dick); color: #8dff5a; }
.ep i { display: block; width: 100%; height: 12px; border: 3px solid var(--tinte); border-radius: 8px; background: #1b1840; overflow: hidden; } .ep u { display: block; height: 100%; background: linear-gradient(90deg, #33e1ff, #8dff5a); transition: width .9s cubic-bezier(.2, .8, .2, 1); text-decoration: none; }
.ep small { font-size: 15px; color: var(--hell); } .ep.auf small { color: var(--gelb); font-weight: 700; }
.leiter { display: flex; flex-direction: column; gap: 8px; max-width: 760px; margin: 0 auto; } .rangkopf { display: flex; flex-direction: column; align-items: center; gap: 8px; margin-bottom: 8px; text-align: center; } .rangkopf p { color: var(--hell); font-size: 17px; } .rangkopf p.klein { font-size: 14px; opacity: .85; max-width: 620px; }
.stufe { display: flex; align-items: center; gap: 12px; padding: 7px 12px; border: 3px solid var(--tinte); border-radius: 12px; background: #2a2660; opacity: .7; } .stufe b { min-width: 34px; height: 34px; display: grid; place-items: center; border: 3px solid var(--tinte); border-radius: 9px; background: #4a4f86; color: #fff; font: 900 17px/1 var(--dick); }
.stufe span { display: flex; flex-direction: column; } .stufe strong { color: #fff; font: 900 17px/1.1 var(--dick); } .stufe small { color: var(--hell); font-size: 13px; }
.stufe.ok { opacity: 1; background: var(--platte); } .stufe.ok b { background: linear-gradient(180deg, #ffe14d, #ff9a1f); color: var(--tinte); } .stufe.jetzt { border-color: var(--gelb); box-shadow: 0 0 0 3px rgba(255, 210, 31, .35); }
@media (max-width: 640px) { .rang.kl > span { display: none; } }
@media (max-height: 520px) { .tmenu .rang { padding-block: 2px 3px; } .tmenu .rang > b { height: 30px; min-width: 30px; font-size: 18px; } }''')
