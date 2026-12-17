# Lackierungen für alle Roboter (werden mit dem Rang freigespielt), neue Bänder und neue Flugspuren.
def apply(p):
    # ---------------------------------------------------------------- Lackierung beim Zeichnen
    p.sub('''  function stempel(g, tab, t2, px) {
    const s = bild(tab, t2, px || 48), k = 1 / s.q;''', '''  var LACK = { id: "werk" };
  function faerben(d, f, t2) {
    const bunt = f.bunt ? (SOCK_ORDER.indexOf(t2) + 1) * 47 % 360 : null;
    for (let i = 0; i < d.length; i += 4) {
      if (d[i + 3] < 8) continue;
      const r = d[i] / 255, gg = d[i + 1] / 255, b = d[i + 2] / 255, mx = Math.max(r, gg, b), mn = Math.min(r, gg, b);
      let l = (mx + mn) / 2, s = 0, h2 = 0;
      if (mx !== mn) {
        const dd = mx - mn;
        s = l > 0.5 ? dd / (2 - mx - mn) : dd / (mx + mn);
        h2 = mx === r ? (gg - b) / dd + (gg < b ? 6 : 0) : mx === gg ? (b - r) / dd + 2 : (r - gg) / dd + 4;
        h2 *= 60;
      }
      if (l < 0.14 || l > 0.94 || s < 0.12 && !f.grau) continue;
      if (bunt != null) h2 = bunt;
      else if (f.hue != null) h2 = f.hue;
      else if (f.h) h2 = (h2 + f.h) % 360;
      s = clamp(s * (f.s == null ? 1 : f.s) + (f.sa || 0), 0, 1);
      l = clamp(f.neg ? 1.08 - l : l * (f.l == null ? 1 : f.l) + (f.la || 0), 0.05, 0.97);
      const q = l < 0.5 ? l * (1 + s) : l + s - l * s, pp = 2 * l - q, hk = h2 / 360;
      const ch = (t3) => {
        t3 = t3 < 0 ? t3 + 1 : t3 > 1 ? t3 - 1 : t3;
        return t3 < 1 / 6 ? pp + (q - pp) * 6 * t3 : t3 < 0.5 ? q : t3 < 2 / 3 ? pp + (q - pp) * (2 / 3 - t3) * 6 : pp;
      };
      d[i] = ch(hk + 1 / 3) * 255;
      d[i + 1] = ch(hk) * 255;
      d[i + 2] = ch(hk - 1 / 3) * 255;
    }
  }
  function lackiert(tab, t2, px) {
    const L3 = typeof LACKE !== "undefined" && LACKE[LACK.id];
    if (!L3 || !L3.f || tab !== BAU) return bild(tab, t2, px);
    const q = px <= 48 ? 48 : px <= 100 ? 100 : 200, key = "L|" + LACK.id + "|" + t2 + q;
    let s = cache.get(key);
    if (!s) {
      const o = bild(tab, t2, px), c = mk(o.c.width, o.c.height), g = c.getContext("2d");
      g.drawImage(o.c, 0, 0);
      try {
        const d = g.getImageData(0, 0, c.width, c.height);
        faerben(d.data, L3.f, t2);
        g.putImageData(d, 0, 0);
      } catch (_) {
      }
      s = { c, q: o.q };
      cache.set(key, s);
    }
    return s;
  }
  function stempel(g, tab, t2, px) {
    const s = tab === BAU && LACK.id !== "werk" ? lackiert(tab, t2, px || 48) : bild(tab, t2, px || 48), k = 1 / s.q;''')

    # ---------------------------------------------------------------- Neue Bänder
    p.sub('''    gold: { name: "Vergoldet", cost: 350, a: "#ffc93a", b: "#fff4c8", m: "gold", info: "Unpraktisch. Teuer. Wunderschön." }
  };''', '''    gold: { name: "Vergoldet", cost: 350, a: "#ffc93a", b: "#fff4c8", m: "gold", info: "Unpraktisch. Teuer. Wunderschön." },
    netz: { name: "Netzwerkkabel", cost: 100, a: "#2f6bff", b: "#ffd21f", m: "kabel", info: "Cat 7. Mindestens." },
    neon: { name: "Neonröhre", cost: 120, a: "#ff3df0", b: "#ffd6fb", m: "plasma", info: "Summt leise. Immer." },
    tarn: { name: "Tarnnetz", cost: 140, a: "#6b8f3a", b: "#d8c27a", m: "band", info: "Jetzt siehst du es, jetzt nicht." },
    glasfaser: { name: "Glasfaser", cost: 150, a: "#3df0ff", b: "#ffffff", m: "stern", info: "Überträgt Schwung mit Lichtgeschwindigkeit." },
    lava: { name: "Lavalampe", cost: 180, a: "#ff5a1f", b: "#ffd21f", m: "doppel", info: "Wird beim Spannen angenehm warm." },
    polar: { name: "Polarlicht", cost: 220, a: "#3dff9a", b: "#b46bff", m: "doppel", info: "Kommt nachts so richtig raus." },
    lochstreifen: { name: "Lochstreifen", need: 5, a: "#e8f0ff", b: "#2f6bff", m: "morse", info: "Programmiert wie früher." },
    kupfer: { name: "Kupferkabel", need: 9, a: "#e07a3a", b: "#ffd0a0", m: "kabel", info: "Leitet gut. Glänzt besser." },
    signal: { name: "Signalfeuer", need: 13, a: "#ff3d3d", b: "#ffd21f", m: "doppel", info: "Für Notfälle. Also immer." },
    ehre: { name: "Ehrenband", need: 15, a: "#ffd21f", b: "#ff3d6e", m: "band", info: "Nur für verdiente Mitarbeiter." },
    platin: { name: "Platin", need: 25, a: "#e8f0ff", b: "#8fa0c0", m: "gold", info: "Noch unpraktischer als Gold." }
  };''')

    # ---------------------------------------------------------------- Neue Flugspuren
    p.sub('''        case "regenbogen":
          for (let i = 0; i < 5; i++) this.add({ k: "dot", x: x - vy / l * (i - 2) * 0.15, y: y + vx / l * (i - 2) * 0.15, g: 0, s: 0.09, c: ["#ff3d4d", "#ff9a1f", "#ffe14d", "#4dff8a", "#33a0ff"][i], life: 0.7, drag: 5 });
          break;''', '''        case "regenbogen":
          for (let i = 0; i < 5; i++) this.add({ k: "dot", x: x - vy / l * (i - 2) * 0.15, y: y + vx / l * (i - 2) * 0.15, g: 0, s: 0.09, c: ["#ff3d4d", "#ff9a1f", "#ffe14d", "#4dff8a", "#33a0ff"][i], life: 0.7, drag: 5 });
          break;
        case "geld":
          if (n % 3 === 0) this.add({ k: "zeichen", x: x + (R() - 0.5) * 0.5, y: y + (R() - 0.5) * 0.5, vx: vx * 0.05, vy: -0.4, g: 3, a: (R() - 0.5) * 0.6, va: (R() - 0.5) * 4, s: 0.5, txt: "€", c: "#ffd21f", life: 1, drag: 1 });
          break;
        case "schrauben":
          if (n % 2 === 0) this.add({ k: "mutter", x, y, vx: (R() - 0.5) * 2, vy: (R() - 0.5) * 2, g: 6, s: 0.14, c: ["#9fb0c6", "#c8d4e2", "#ffd21f"][n % 3], life: 0.9, drag: 1 });
          break;
        case "zahnrad":
          if (n % 3 === 0) this.add({ k: "zahn", x, y, vx: (R() - 0.5) * 1.5, vy: (R() - 0.5) * 1.5, g: 5, s: 0.2, c: ["#ffd21f", "#c8d4e2", "#ff9a1f"][n % 3], life: 1, drag: 1 });
          break;
        case "laserspur":
          this.add({ k: "spark", x, y, vx: -vx * 0.05, vy: -vy * 0.05, g: 0, s: 0.24, c: n % 2 ? "#ff3d4d" : "#ffd0d0", life: 0.4, drag: 2 });
          break;
        case "plasma":
          for (let i = 0; i < 2; i++) this.add({ k: "spark", x: x + (R() - 0.5) * 0.6, y: y + (R() - 0.5) * 0.6, vx: (R() - 0.5) * 3, vy: (R() - 0.5) * 3, g: 0, s: 0.18, c: ["#b46bff", "#8ff4ff", "#ff6bd8"][(n + i) % 3], life: 0.3, drag: 2 });
          break;''')
    p.sub('''    regenbogen: { name: "RGB-Beleuchtung", cost: 220, info: "Macht 20 % schneller. Gefühlt." }
  };''', '''    regenbogen: { name: "RGB-Beleuchtung", cost: 220, info: "Macht 20 % schneller. Gefühlt." },
    schrauben: { name: "Schraubenregen", cost: 90, info: "Hält nicht. Fliegt aber schön." },
    geld: { name: "Geldregen", cost: 160, info: "Boni für alle! Außer für dich." },
    zahnrad: { name: "Getriebeschaden", need: 7, info: "Verliert unterwegs ein paar Zahnräder." },
    laserspur: { name: "Laserspur", need: 10, info: "Pew. Pew. Pew." },
    plasma: { name: "Plasmaschweif", need: 20, info: "Wie Spule, nur hinten." }
  };
  // Lackierungen: gelten für alle Roboter, werden über den Rang freigespielt
  var LACKE = {
    werk: { name: "Werkslack", need: 1, info: "So kamen sie aus der Fabrik. Jeder in seiner Farbe." },
    rost: { name: "Flugrost", need: 2, f: { hue: 24, s: 0.55, l: 0.85 }, info: "Patina ist auch eine Farbe." },
    feuer: { name: "Feuerwehrrot", need: 4, f: { hue: 356, s: 1.15, sa: 0.1 }, info: "Tatütata. Aus dem Weg." },
    eis: { name: "Eisblau", need: 6, f: { hue: 195, s: 0.8, l: 1.12 }, info: "Bleibt cool. Auch beim Aufprall." },
    neon: { name: "Neongrün", need: 8, f: { hue: 112, s: 1.25, sa: 0.15, l: 1.05 }, info: "Leuchtet nicht. Sieht aber so aus." },
    tarn: { name: "Tarnfarbe", need: 10, f: { hue: 78, s: 0.45, l: 0.78 }, info: "Für unauffällige Einsätze. Hilft nicht." },
    pink: { name: "Bonbonrosa", need: 12, f: { hue: 322, s: 1.1, l: 1.08 }, info: "Süß. Und trotzdem gefährlich." },
    lila: { name: "Königslila", need: 14, f: { hue: 272, s: 1.05 }, info: "Für Roboter mit Ambitionen." },
    negativ: { name: "Negativ", need: 16, f: { h: 180, neg: 1 }, info: "Alles umgekehrt. Wie im Konzern." },
    tief: { name: "Tarnkappe", need: 18, f: { s: 0.15, l: 0.5, grau: 1 }, info: "Schwarz wie die Nachtschicht." },
    chrom: { name: "Chrom", need: 22, f: { s: 0.06, l: 1.18, la: 0.05, grau: 1 }, info: "Spiegelt. Vor allem Gegner." },
    gold: { name: "Blattgold", need: 26, f: { hue: 46, s: 1.05, sa: 0.2, l: 1.1 }, info: "Für Roboter, die es geschafft haben." },
    bunt: { name: "Bunte Truppe", need: 30, f: { bunt: 1, s: 1.1, sa: 0.1 }, info: "Jeder in einer anderen Farbe. Höchster Rang." }
  };''')

    # Lackierung beim Laden der Einstellungen übernehmen
    p.sub('''      this.game.skin = S.d.skin;
      this.game.trailKind = S.d.trail;
    }''', '''      this.game.skin = S.d.skin;
      this.game.trailKind = S.d.trail;
      LACK.id = LACKE[S.d.lack] && rangInfo(S.d.xp || 0).r >= LACKE[S.d.lack].need ? S.d.lack : "werk";
    }''')
