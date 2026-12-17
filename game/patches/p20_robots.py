# Vier neue Roboter: Magnus (Magnet, G), Kurve (Bumerang, B), Lux (Laser, L), Nullpunkt (Schwarzes Loch, X)
# plus drei neue Bosse für die neuen Welten (nutzen vorhandene Grafiken, eingefärbt).
def apply(p):
    # ------------------------------------------------------------------ Daten
    p.sub('''      info: "Bis zu 3 Klicks im Flug: Kurier wirft Pakete ab, die beim Aufprall explodieren.",
      bio: "Stellt zu. Klingelt nie.",
      mul: {}
    }
  };
  var SOCK_ORDER = ["ringo", "sprinti", "zenzi", "oma", "mief", "polly", "flausch", "klaus"];
  var SOCK_KEY = { R: "ringo", S: "sprinti", Z: "zenzi", O: "oma", M: "mief", P: "polly", F: "flausch", K: "klaus" };''',
'''      info: "Bis zu 3 Klicks im Flug: Kurier wirft Pakete ab, die beim Aufprall explodieren.",
      bio: "Stellt zu. Klingelt nie.",
      mul: {}
    },
    magnet: {
      name: "Magnus",
      art: "Schrottplatzmagnet",
      r: 0.5,
      dens: 2.1,
      v: 22.5,
      fric: 0.5,
      rest: 0.15,
      skill: "Anziehung",
      info: "Klick im Flug: Magnus bleibt kurz in der Luft stehen und zieht Stahl, Akkus und Gegner an sich. Dann stößt er alles mit einem Ruck weg.",
      bio: "Hat eine anziehende Persönlichkeit. Vor allem für Büroklammern.",
      mul: { blech: 1.4 }
    },
    bumerang: {
      name: "Kurve",
      art: "Rückholdrohne",
      r: 0.44,
      dens: 1.8,
      v: 24,
      fric: 0.45,
      rest: 0.25,
      skill: "Kehrtwende",
      info: "Klick im Flug: Kurve dreht um und fliegt zurück. Perfekt für Gegner, die sich hinter einer Mauer verstecken.",
      bio: "Kommt immer zurück. Wie unbezahlte Überstunden.",
      mul: {}
    },
    laser: {
      name: "Lux",
      art: "Vermessungsroboter mit Laserauge",
      r: 0.46,
      dens: 1.8,
      v: 23,
      fric: 0.5,
      rest: 0.2,
      skill: "Laserstrahl",
      info: "Klick im Flug: Lux feuert einen Laserstrahl dorthin, wo du hinklickst. Er schneidet durch Glas, Karton, Ketten und Gegner. Stahl hält ihn auf.",
      bio: "Wollte eigentlich nur Entfernungen messen.",
      mul: { glas: 1.3 }
    },
    loch: {
      name: "Nullpunkt",
      art: "Experimenteller Gravitationsspeicher",
      r: 0.48,
      dens: 2,
      v: 22.5,
      fric: 0.5,
      rest: 0.1,
      skill: "Schwarzes Loch",
      info: "Klick im Flug: Nullpunkt wird zum schwarzen Loch und saugt alles in der Nähe an. Nach anderthalb Sekunden knallt es.",
      bio: "Ist innen leer. Und trotzdem unfassbar schwer.",
      mul: {}
    }
  };
  var SOCK_ORDER = ["ringo", "sprinti", "zenzi", "oma", "mief", "polly", "flausch", "klaus", "magnet", "bumerang", "laser", "loch"];
  var SOCK_KEY = { R: "ringo", S: "sprinti", Z: "zenzi", O: "oma", M: "mief", P: "polly", F: "flausch", K: "klaus", G: "magnet", B: "bumerang", L: "laser", X: "loch" };''')

    p.sub('''    mottilda: { name: "Direktor", r: 1.2, hp: 130, armor: 0, pts: 25e3, dens: 0.8, boss: true, fly: true, bio: "Hat noch nie etwas repariert. Nur ersetzt." }
  };''', '''    mottilda: { name: "Direktor", r: 1.2, hp: 130, armor: 0, pts: 25e3, dens: 0.8, boss: true, fly: true, bio: "Hat noch nie etwas repariert. Nur ersetzt." },
    lagerleitung: { name: "Lagerleitung", art: "berta", tint: 150, r: 1.1, hp: 85, armor: 0, pts: 15e3, dens: 0.95, boss: true, bio: "Weiß genau, wo alles steht. Hat es nur nie angefasst." },
    laborleitung: { name: "Laborleitung", art: "dok", tint: 200, r: 0.95, hp: 95, armor: 25, pts: 18e3, dens: 0.8, boss: true, fly: true, bio: "Forscht an Robotern, die nie kaputtgehen. Bisher nur auf Folien." },
    vorstand: { name: "Vorstand", art: "mottilda", tint: 255, r: 1.3, hp: 170, armor: 0, pts: 4e4, dens: 0.8, boss: true, fly: true, bio: "Hat den Direktor eingestellt. Und ersetzt. Und wieder eingestellt." }
  };''')

    # ------------------------------------------------------------------ Simulation
    p.sub('''      this.clouds = [];
      this.queue = [];''', '''      this.clouds = [];
      this.holes = [];
      this.queue = [];''')
    p.sub('''    canLaunch() {
      for (const p of this.proj) {''', '''    canLaunch() {
      if (this.holes.length) return false;
      for (const p of this.proj) {''')
    p.sub('if (this.timers.length || this.clouds.length) return true;', 'if (this.timers.length || this.clouds.length || this.holes.length) return true;')
    p.sub('const late = { mief: 3, flausch: 1.2, polly: 1.2, ringo: 0, sprinti: 0.25, zenzi: 0.12, oma: 0.1, klaus: 0.25 }[p.type] || 0;',
          'const late = { mief: 3, flausch: 1.2, polly: 1.2, ringo: 0, sprinti: 0.25, zenzi: 0.12, oma: 0.1, klaus: 0.25, magnet: 0.4, bumerang: 0, laser: 0.25, loch: 0.5 }[p.type] || 0;')
    p.sub('''          p.body.setLinearVelocity(V(v.x, Math.max(v.y, -1) + 3.4));
          break;
        }
      }
      this.events.push(ev);''', '''          p.body.setLinearVelocity(V(v.x, Math.max(v.y, -1) + 3.4));
          break;
        }
        case "magnet": {
          p.magnet = 0.9;
          p.body.setLinearVelocity(V(v.x * 0.3, Math.max(v.y * 0.3, 0.6)));
          p.body.setGravityScale(0.12);
          break;
        }
        case "bumerang": {
          const dir = v.x >= 0 ? -1 : 1;
          p.body.setLinearVelocity(V(dir * Math.max(Math.abs(v.x) * 1.05, 13), Math.max(v.y * 0.2, -2.5) + 3.5));
          p.kurve = 0.8;
          ev.dir = dir;
          break;
        }
        case "laser": {
          ev.n = this._laser(p, tx, ty);
          p.body.setLinearVelocity(V(v.x * 0.8, v.y * 0.8 + 1));
          break;
        }
        case "loch": {
          this.holes.push({ x: pos.x, y: pos.y, t: 0, dur: 1.5, R: 5.2 });
          this._removeProj(p);
          this.active = null;
          break;
        }
      }
      this.events.push(ev);''')
    # Laser: Strahl per Raycast, schneidet weiche Teile, Stahl und Wände halten ihn auf
    p.before('''    explode(x, y, R, power, dmg, src) {''', '''    _laser(p, tx, ty) {
      const pos = p.body.getPosition(), v = p.body.getLinearVelocity();
      let dx = v.x, dy = v.y;
      if (tx != null) {
        dx = tx - pos.x;
        dy = ty - pos.y;
      }
      const l = Math.hypot(dx, dy) || 1, ux = dx / l, uy = dy / l, L3 = 13;
      const x1 = pos.x + ux * (p.r + 0.05), y1 = pos.y + uy * (p.r + 0.05);
      const hits = [];
      this.world.rayCast(V(x1, y1), V(x1 + ux * L3, y1 + uy * L3), (f, pt, n, fr) => {
        const d = f.getBody().getUserData();
        if (d && d !== p && d.kind !== "proj") hits.push({ d, x: pt.x, y: pt.y, fr });
        return 1;
      });
      hits.sort((a, b) => a.fr - b.fr);
      let pow = 1, ex = x1 + ux * L3, ey = y1 + uy * L3, n = 0;
      const seen = /* @__PURE__ */ new Set();
      for (const hh of hits) {
        const o = hh.d;
        if (seen.has(o)) continue;
        seen.add(o);
        if (o.kind === "static") {
          ex = hh.x;
          ey = hh.y;
          break;
        }
        if (o.dead) continue;
        const mm = o.body.getMass();
        o.body.setAwake(true);
        o.body.applyLinearImpulse(V(ux * Math.min(mm, 2 + mm * 0.3) * 1.4, uy * Math.min(mm, 2 + mm * 0.3) * 1.4 + 0.4), V(hh.x, hh.y), true);
        n++;
        if (o.kind === "moth") {
          this._hurtMoth(o, 16 * pow, { kind: "laser", type: "laser" }, hh.x, hh.y);
          pow *= 0.6;
        } else if (o.kind === "block") {
          if (o.bomb) {
            this._hurtBlock(o, 99, p);
            continue;
          }
          const m = o.mat;
          this._hurtBlock(o, ({ glas: 60, karton: 45, schwamm: 30, holz: 26, seife: 20, blech: 14 }[m] || 20) * pow, p);
          if (m === "blech") {
            ex = hh.x;
            ey = hh.y;
            break;
          }
          pow *= { glas: 0.8, karton: 0.75, schwamm: 0.5, holz: 0.45, seife: 0.4 }[m] || 0.5;
          if (pow < 0.22) {
            ex = hh.x;
            ey = hh.y;
            break;
          }
        }
      }
      const bl = Math.hypot(ex - x1, ey - y1);
      for (const r of this.ropes) if (!r.dead) {
        const a = r.j.getAnchorA(), b = r.j.getAnchorB();
        for (let s = 0; s <= bl; s += 0.12) if (segDist(x1 + ux * s, y1 + uy * s, a.x, a.y, b.x, b.y) < 0.14) {
          this._cutRope(r);
          n++;
          break;
        }
      }
      this.events.push({ e: "laser", x1, y1, x2: ex, y2: ey, n });
      return n;
    }
''')
    # Magnet zieht im Flug an, Schwarzes Loch saugt alles an
    p.sub('''      if (p.hitT >= 0) {
        const v = b.getLinearVelocity();
        b.setLinearVelocity(V(v.x * 0.992, v.y));
      }
    }
    _applyHit(t2, src, h2) {''', '''      if (p.hitT >= 0) {
        const v = b.getLinearVelocity();
        b.setLinearVelocity(V(v.x * 0.992, v.y));
      }
      if (p.magnet > 0) {
        const R = 5;
        const pull = (o, k) => {
          if (o.dead) return;
          const q2 = o.body.getPosition(), dx = q.x - q2.x, dy = q.y - q2.y, d = Math.hypot(dx, dy);
          if (d > R || d < 0.3) return;
          const mm = o.body.getMass(), f = Math.min(mm, 2 + mm * 0.4) * k * (1 - d / R * 0.7) * 30;
          o.body.setAwake(true);
          o.body.applyForceToCenter(V(dx / d * f, dy / d * f), true);
          if (o.fly) o.stun = Math.max(o.stun, 0.25);
        };
        for (const o of this.blocks) pull(o, o.mat === "blech" ? 1 : o.bomb ? 0.8 : 0.08);
        for (const o of this.moths) pull(o, o.boss ? 0.2 : 0.55);
      }
    }
    _applyHit(t2, src, h2) {''')
    p.sub('''      if (p.grow > 0) this._inflate(p);''', '''      if (p.magnet > 0) {
        p.magnet -= DT;
        if (p.magnet <= 0) {
          p.magnet = 0;
          b.setGravityScale(1);
          this.explode(pos.x, pos.y, 2.3, 6, 6, "magnet");
        }
      }
      if (p.kurve > 0) p.kurve -= DT;
      if (p.grow > 0) this._inflate(p);''')
    p.sub('''      if (this.clouds.length) this.clouds = this.clouds.filter((c) => c.t < c.dur);''', '''      if (this.clouds.length) this.clouds = this.clouds.filter((c) => c.t < c.dur);
      if (this.holes.length) {
        for (const c of this.holes) {
          c.t += DT;
          const pull = (o, k) => {
            if (o.dead || o.hidden > 0) return;
            const q = o.body.getPosition(), dx = c.x - q.x, dy = c.y - q.y, d = Math.hypot(dx, dy);
            if (d > c.R || d < 0.05) return;
            const m = o.body.getMass(), f = Math.min(m, 3 + m * 0.35) * k * (1 - d / c.R * 0.75) * 26;
            o.body.setAwake(true);
            o.body.applyForceToCenter(V(dx / d * f - dy / d * f * 0.3, dy / d * f + dx / d * f * 0.3 + m * GRAVITY * 0.5 * k), true);
            if (o.fly) o.stun = Math.max(o.stun, 0.3);
          };
          for (const b of this.blocks) pull(b, 1);
          for (const m of this.moths) {
            pull(m, m.boss ? 0.35 : 1);
            if (m.dead) continue;
            const q = m.body.getPosition();
            if (Math.hypot(q.x - c.x, q.y - c.y) < 1.4) {
              m.hp -= (m.armor > 0 ? 3 : 6) * DT;
              if (m.hp <= 0) this._killMoth(m, { kind: "loch", type: "loch" });
            }
          }
          for (const pp of this.proj) if (!pp.iron && !pp.dead) pull(pp, 0.6);
          if (c.t >= c.dur && !c.done) {
            c.done = true;
            this.explode(c.x, c.y, 3, 9, 13, "loch");
          }
        }
        this.holes = this.holes.filter((c) => !c.done);
      }''')

    # ------------------------------------------------------------------ Aussehen
    p.sub('''    klaus: { a: "#a05cff", led: "#8dff5a" }
  };''', '''    klaus: { a: "#a05cff", led: "#8dff5a" },
    magnet: { a: "#e0354f", led: "#ffe14d" },
    bumerang: { a: "#19c2a6", led: "#ffffff" },
    laser: { a: "#e3e8f2", led: "#ff3d4d" },
    loch: { a: "#2a1a55", led: "#e07bff" }
  };''')
    p.sub('''      scheibe(g, 0.06, -0.04, 1.4, 0.52);
    }
  };
  var ECK = ''', '''      scheibe(g, 0.06, -0.04, 1.4, 0.52);
    },
    magnet(g) {
      const c = SOCK_COL.magnet.a;
      curve(g, INK, 0.66, "M-.52 -.6 C-.52 -1.56 .52 -1.56 .52 -.6");
      curve(g, c, 0.46, "M-.52 -.6 C-.52 -1.56 .52 -1.56 .52 -.6");
      curve(g, "rgba(255,255,255,.35)", 0.1, "M-.62 -.9 C-.6 -1.28 -.3 -1.42 0 -1.42");
      for (const s of [-1, 1]) cel(g, rect(s * 0.52 - 0.25, -0.9, 0.5, 0.3, 0.06), "#dfe6f0", { lw: 0.07, sh: "#8e9ab8" });
      cel(g, rect(-0.98, -0.66, 1.96, 1.62, 0.42), "#5d6888", { in: (g2) => {
        rost(g2, 19, 6);
        glanz(g2, -0.5, -0.46, 0.3, 0.1, -0.4, 0.35);
      } });
      warn(g, -0.92, 0.62, 1.84, 0.2, 8, c, "#17152b");
      scheibe(g, 0.04, -0.12, 1.36, 0.54);
      for (const [x, y] of [[-0.78, 0.34], [0.78, 0.34]]) niete(g, x, y);
    },
    bumerang(g) {
      const c = SOCK_COL.bumerang.a;
      cel(g, P("M-.2 .02 C-.9 .16 -1.5 -.12 -1.66 -.66 C-1.2 -.52 -.8 -.6 -.42 -.8 Z"), dark(c, 0.12), { lw: 0.07 });
      cel(g, P("M-.24 .34 C-.86 .62 -1.3 1 -1.42 1.42 C-1 1.12 -.52 1.02 -.08 .9 Z"), dark(c, 0.12), { lw: 0.07 });
      cel(g, circ(0, 0, 0.92), c, { in: (g2) => {
        rost(g2, 23, 4);
        glanz(g2, -0.36, -0.56, 0.28, 0.1, -0.5, 0.4);
        g2.fillStyle = "#ffd21f";
        g2.fillRect(-1, 0.52, 2, 0.13);
      } });
      scheibe(g, 0.16, -0.1, 1.3, 0.5);
      niete(g, -0.62, 0.28);
      niete(g, -0.5, -0.56);
    },
    laser(g) {
      const c = SOCK_COL.laser.a;
      for (const s of [-1, 1]) {
        line(g, INK, 0.2, s * 0.32, 0.66, s * 0.66, 1.04);
        line(g, "#7f90a8", 0.08, s * 0.32, 0.66, s * 0.66, 1.04);
      }
      cel(g, rect(-0.98, -0.86, 1.72, 1.6, 0.3), c, { sh: "#a9b3c9", in: (g2) => {
        glanz(g2, -0.5, -0.66, 0.3, 0.09, -0.3, 0.6);
        g2.fillStyle = "#ff3d4d";
        g2.fillRect(-1, 0.42, 2, 0.14);
      } });
      cel(g, circ(0.7, -0.04, 0.48), "#3a3f5a", { lw: 0.08 });
      const q = g.createRadialGradient(0.78, -0.1, 0.02, 0.7, -0.04, 0.34);
      q.addColorStop(0, "#ffe0e0");
      q.addColorStop(0.35, "#ff3030");
      q.addColorStop(1, "#5a0010");
      g.fillStyle = q;
      g.beginPath();
      g.arc(0.7, -0.04, 0.33, 0, TAU);
      g.fill();
      scheibe(g, -0.3, -0.42, 0.9, 0.38);
      for (const [x, y] of [[-0.76, 0.2], [-0.2, 0.2]]) niete(g, x, y);
    },
    loch(g) {
      const p2 = circ(0, 0, 0.92), q = g.createRadialGradient(-0.2, -0.25, 0.05, 0, 0, 0.92);
      g.lineWidth = 0.18;
      g.strokeStyle = INK;
      g.stroke(p2);
      q.addColorStop(0, "#6a3cc8");
      q.addColorStop(0.55, SOCK_COL.loch.a);
      q.addColorStop(1, "#0b0620");
      g.fillStyle = q;
      g.fill(p2);
      glanz(g, -0.4, -0.55, 0.26, 0.09, -0.6, 0.35);
      cel(g, rect(-0.12, -1.24, 0.24, 0.38, 0.06), "#39485e", { lw: 0.06 });
      scheibe(g, 0, -0.1, 1.2, 0.46, { c: "#05010f" });
    }
  };
  var ECK = ''')
    p.sub('''        augen(g, 0.06, -0.04, 1.4, 0.52, C2.led, st);
        break;
      }
    }
  }
  function drawToe(g, i, st) {''', '''        augen(g, 0.06, -0.04, 1.4, 0.52, C2.led, st);
        break;
      }
      case "magnet": {
        if (m === "fly" || m === "aim") {
          g.strokeStyle = "#ff8aa0";
          g.lineWidth = 0.05;
          for (let i = 0; i < 3; i++) {
            const k = (t2 * 1.8 + i / 3) % 1;
            g.globalAlpha *= 1 - k;
            g.beginPath();
            g.arc(0, -1.1, 0.3 + k * 0.8, Math.PI * 1.15, Math.PI * 1.85);
            g.stroke();
            g.globalAlpha /= Math.max(1e-3, 1 - k);
          }
        }
        stempel(g, BAU, type, u);
        augen(g, 0.04, -0.12, 1.36, 0.54, C2.led, st);
        break;
      }
      case "bumerang":
        if (s > 0.3) for (let i = 0; i < 3; i++) line(g, "rgba(150,255,235,.5)", 0.06, -1.1 - i * 0.18, -0.4 + i * 0.4, -1.6 - i * 0.3 - s * 0.4, -0.4 + i * 0.4);
        stempel(g, BAU, type, u);
        augen(g, 0.16, -0.1, 1.3, 0.5, C2.led, st);
        break;
      case "laser": {
        const pu = 0.5 + 0.5 * Math.sin(t2 * 6);
        stempel(g, BAU, type, u);
        leucht(g, 0.7, -0.04, 0.6 + pu * 0.3 + (m === "aim" ? 0.4 : 0), "#ff3030", 0.35 + pu * 0.2);
        augen(g, -0.3, -0.42, 0.9, 0.38, C2.led, st, { e: 0.17 });
        break;
      }
      case "loch": {
        const ring = (a0, a1) => {
          g.save();
          g.lineCap = "round";
          g.lineWidth = 0.24;
          g.strokeStyle = INK;
          g.beginPath();
          g.ellipse(0, 0.06, 1.48, 0.38, -0.25, a0, a1);
          g.stroke();
          g.lineWidth = 0.1;
          g.strokeStyle = "#c48bff";
          g.stroke();
          g.restore();
        };
        leucht(g, 0, 0, 1.7, "#9b5cff", m === "hit" || m === "sad" ? 0.15 : 0.38);
        ring(Math.PI, TAU);
        stempel(g, BAU, type, u);
        augen(g, 0, -0.1, 1.2, 0.46, C2.led, st);
        ring(0, Math.PI);
        for (let i = 0; i < 3; i++) {
          const w = t2 * 1.6 + i * 2.1, x = Math.cos(w) * 1.48, y = Math.sin(w) * 0.38, c = Math.cos(-0.25), sn = Math.sin(-0.25);
          if (Math.sin(w) < 0) continue;
          g.fillStyle = "#f2d6ff";
          g.beginPath();
          g.arc(x * c - y * sn, 0.06 + x * sn + y * c, 0.1, 0, TAU);
          g.fill();
        }
        break;
      }
    }
  }
  function drawToe(g, i, st) {''')

    # Bosse: vorhandene Grafik, eingefärbt (Canvas-Filter, wo der Browser ihn kann)
    p.sub('''  function drawMoth(g, t2, st, unitPx) {''', '''  function drawMoth(g, t2, st, unitPx) {
    const AL = MOTHS[t2] && MOTHS[t2].art;
    if (AL) {
      g.save();
      if ("filter" in g) g.filter = `hue-rotate(${MOTHS[t2].tint || 0}deg) saturate(1.15)`;
      const k = MOTHS[t2].r / MOTHS[AL].r;
      if (k !== 1) g.scale(k, k);
      drawMoth(g, AL, st, (unitPx || 48) * k);
      g.restore();
      return;
    }''')
    p.sub('fx.kill(e, MOTH_COL[e.t]);', 'fx.kill(e, MOTH_COL[e.t] || MOTH_COL[(MOTHS[e.t] || {}).art]);')
    p.sub('this.fx.kill(e, MOTH_COL[opf]);', 'this.fx.kill(e, MOTH_COL[opf] || MOTH_COL[(MOTHS[opf] || {}).art]);')

    # ------------------------------------------------------------------ Darstellung im Spiel
    p.sub('''      const c = { ringo: "#7ff0ff", sprinti: "#ffb52e", zenzi: "#c9a6ff", oma: "#dce8f5", mief: "#b6ff3a", polly: "#8ff4ff", flausch: "#ffe14d", klaus: "#8dff5a" }[e.type];''',
          '''      const c = { ringo: "#7ff0ff", sprinti: "#ffb52e", zenzi: "#c9a6ff", oma: "#dce8f5", mief: "#b6ff3a", polly: "#8ff4ff", flausch: "#ffe14d", klaus: "#8dff5a", magnet: "#ff6a84", bumerang: "#5dffe0", laser: "#ff4d5e", loch: "#c48bff" }[e.type];''')
    p.sub('''      if (e.type === "klaus") fx.puff(e.x, e.y - 0.5, "#c9884a", 4, 0.2, 2);''', '''      if (e.type === "klaus") fx.puff(e.x, e.y - 0.5, "#c9884a", 4, 0.2, 2);
      if (e.type === "magnet") for (let i = 0; i < 3; i++) fx.ring(e.x, e.y, 2 + i * 1.5, "#ff6a84", 0.3 + i * 0.12, 0.1);
      if (e.type === "bumerang") for (let i = 0; i < 10; i++) fx.add({ k: "spark", x: e.x, y: e.y, vx: -e.dir * (2 + Math.random() * 6), vy: (Math.random() - 0.5) * 5, g: 0, c: i % 2 ? "#5dffe0" : "#ffffff", life: 0.3 });
      if (e.type === "loch") {
        fx.stern(e.x, e.y, 1.6, "#c48bff", 0.3);
        this._shake(0.2);
      }''')
    p.sub('''          case "zap":
            fx.zap(e.pts);''', '''          case "laser":
            fx.zaps.push({ seg: [[e.x1, e.y1], [e.x2, e.y2]], t: 0, life: 0.38, gerade: 1, cols: [[0.75, "rgba(255,40,60,.35)"], [0.32, "#ff4d5e"], [0.12, "#fff0f0"]] });
            fx.sparks(e.x2, e.y2, "#ff6a6a", 10, 9);
            fx.stern(e.x2, e.y2, 0.9, "#ff4d5e", 0.25);
            this.flash = Math.max(this.flash, 0.12);
            this._shake(0.16);
            this.h.on("laser", { n: e.n });
            break;
          case "zap":
            fx.zap(e.pts);''')
    p.sub('''        for (const [w, c] of [[0.6, "rgba(90,230,255,.3)"], [0.28, "#7cf1ff"], [0.11, "#ffffff"]]) {
          g.lineWidth = w * (1 - u * 0.5);
          g.strokeStyle = c;
          g.beginPath();
          z.seg.forEach((q, i) => {
            const jx = (Math.random() - 0.5) * 0.14, jy = (Math.random() - 0.5) * 0.14;''', '''        for (const [w, c] of z.cols || [[0.6, "rgba(90,230,255,.3)"], [0.28, "#7cf1ff"], [0.11, "#ffffff"]]) {
          g.lineWidth = w * (1 - u * 0.5);
          g.strokeStyle = c;
          g.beginPath();
          z.seg.forEach((q, i) => {
            const jx = z.gerade ? 0 : (Math.random() - 0.5) * 0.14, jy = z.gerade ? 0 : (Math.random() - 0.5) * 0.14;''')
    p.sub('''      for (const c of S2.clouds) this._cloud(g, c, T2);''', '''      for (const c of S2.clouds) this._cloud(g, c, T2);
      for (const c of S2.holes) this._hole(g, c, T2);''')
    p.sub('''    _cloud(g, c, T2) {''', '''    _hole(g, c, T2) {
      const u = c.t / c.dur, a = Math.min(1, c.t * 5) * (u > 0.88 ? Math.max(0, 1 - (u - 0.88) / 0.12) : 1);
      g.save();
      g.translate(c.x, c.y);
      leucht(g, 0, 0, c.R * 0.6, "#9b5cff", a * 0.55);
      for (let i = 0; i < 3; i++) {
        g.globalAlpha = a * (0.55 - i * 0.12);
        g.strokeStyle = i ? "#c48bff" : "#f2d6ff";
        g.lineWidth = 0.09;
        g.beginPath();
        for (let k = 0; k <= 48; k++) {
          const w = k / 48 * TAU * 2 + T2 * (5 + i) + i * 2, rr = (1.5 + i * 1.2) * (1 - k / 48 * 0.82);
          g.lineTo(Math.cos(w) * rr, Math.sin(w) * rr * 0.8);
        }
        g.stroke();
      }
      g.globalAlpha = a;
      g.fillStyle = "#05010f";
      g.beginPath();
      g.arc(0, 0, 0.55 + Math.sin(T2 * 12) * 0.05, 0, TAU);
      g.fill();
      g.strokeStyle = "#e9c8ff";
      g.lineWidth = 0.07;
      g.stroke();
      g.restore();
      g.globalAlpha = 1;
      if (Math.random() < 0.7) {
        const w = Math.random() * TAU, r = c.R * (0.5 + Math.random() * 0.4);
        this.fx.add({ k: "dot", x: c.x + Math.cos(w) * r, y: c.y + Math.sin(w) * r, vx: -Math.cos(w) * r * 2.4, vy: -Math.sin(w) * r * 2.4, g: 0, s: 0.07, c: Math.random() < 0.5 ? "#c48bff" : "#f2d6ff", life: 0.4, drag: 0 });
      }
    }
    _cloud(g, c, T2) {''')
    p.sub('''      if (p.type === "mief" && Math.random() < 0.4) this.fx.add({ k: "dust", x, y, vx: Math.random() - 0.5, vy: 1, g: -0.6, s: 0.2, c: "#9dff3a", life: 0.7 });''',
          '''      if (p.type === "mief" && Math.random() < 0.4) this.fx.add({ k: "dust", x, y, vx: Math.random() - 0.5, vy: 1, g: -0.6, s: 0.2, c: "#9dff3a", life: 0.7 });
      if (p.magnet > 0 && Math.random() < 0.8) {
        const w = Math.random() * TAU, r = 3 + Math.random() * 3;
        this.fx.add({ k: "spark", x: x + Math.cos(w) * r, y: y + Math.sin(w) * r, vx: -Math.cos(w) * r * 3, vy: -Math.sin(w) * r * 3, g: 0, s: 0.16, c: Math.random() < 0.5 ? "#ff6a84" : "#ffd0d8", life: 0.3, drag: 0 });
      }''')
    p.sub('''      const C2 = { mief: ["#b6ff3a", "#e6ff9a", "#4d9e2a"], kugel: ["#ffd21f", "#ff6a2a", "#3a3560"], paket: ["#ffb52e", "#ff5a5a", "#3a3560"], oma: ["#a9aecb", "#dfe4ff", "#6a6f96"], eisen: ["#ffb52e", "#ffffff", "#3a3560"] }[e.src] || ["#ffb52e", "#ffe9b0", "#3a3560"];''',
          '''      const C2 = { mief: ["#b6ff3a", "#e6ff9a", "#4d9e2a"], kugel: ["#ffd21f", "#ff6a2a", "#3a3560"], paket: ["#ffb52e", "#ff5a5a", "#3a3560"], oma: ["#a9aecb", "#dfe4ff", "#6a6f96"], eisen: ["#ffb52e", "#ffffff", "#3a3560"], magnet: ["#ff6a84", "#ffd0d8", "#3a3560"], loch: ["#c48bff", "#f2d6ff", "#1a0a3a"] }[e.src] || ["#ffb52e", "#ffe9b0", "#3a3560"];''')
    p.sub('''      this._shake({ oma: 0.35, kugel: 0.4, mief: 0.4, paket: 0.2, eisen: 0.7 }[e.src] || 0.3);''',
          '''      this._shake({ oma: 0.35, kugel: 0.4, mief: 0.4, paket: 0.2, eisen: 0.7, magnet: 0.25, loch: 0.55 }[e.src] || 0.3);''')

    # ------------------------------------------------------------------ Klang
    p.sub('''            case "klaus":
              tone("puls", 880, 0, 0.05, 0.16);
              tone("puls", 587, 0, 0.09, 0.16, 0.07);
              break;''', '''            case "klaus":
              tone("puls", 880, 0, 0.05, 0.16);
              tone("puls", 587, 0, 0.09, 0.16, 0.07);
              break;
            case "magnet":
              tone("sine", 95, 60, 0.6, 0.32);
              tone("puls", 190, 120, 0.5, 0.07, 0.02);
              break;
            case "bumerang":
              tone("sine", 950, 320, 0.25, 0.2);
              nz(0.25, "bandpass", 2400, 2, 0.15, 0, 600);
              break;
            case "laser":
              tone("sawtooth", 1900, 320, 0.22, 0.13);
              tone("puls", 2500, 900, 0.18, 0.07, 0.01);
              break;
            case "loch":
              tone("sine", 230, 40, 1.2, 0.34);
              nz(1, "lowpass", 400, 1, 0.24, 0, 90);
              break;''')
