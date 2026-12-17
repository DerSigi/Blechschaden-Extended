// Testbot (läuft im Browser mit ?test=1): prüft Level auf Stabilität und sucht eine Lösung.
// Wird per page.addScriptTag eingebunden; nutzt window.__bs.
window.botLib = (() => {
  const B = window.__bs;
  const deg = Math.PI / 180;

  function settleCheck(L) {
    const s = new B.Sim(L, {});
    return { sim: s, drift: s.settleDrift, alive: s.mothsLeft(), total: L.m.length };
  }

  function runShot(snap, type, ang, pow, skill, maxT = 9) {
    const s = new B.Sim(snap, { noSettle: true });
    const S2 = B.SOCKS[type], v = S2.v * pow;
    s.launch(type, Math.cos(ang) * v, Math.sin(ang) * v);
    const start = s.t;
    let used = false, quiet = 0;
    while (s.t - start < maxT) {
      s.step();
      s.events.length = 0;
      const t = s.t - start;
      const a = s.active;
      if (!used && skill != null && a && !a.dead) {
        const hit = a.hitT >= 0;
        if ((skill === 'hit' && hit) || (typeof skill === 'number' && t >= skill)) {
          const q = a.body.getPosition(), vv = a.body.getLinearVelocity();
          // Zielpunkt: in Flugrichtung bzw. zum nächsten Gegner
          let tx = q.x + vv.x, ty = q.y + vv.y;
          let best = 1e9;
          for (const m of s.moths) if (!m.dead) {
            const p = m.body.getPosition(), d = Math.hypot(p.x - q.x, p.y - q.y);
            if (p.x > q.x - 1 && d < best) { best = d; tx = p.x; ty = p.y; }
          }
          s.useSkill(tx, ty);
          used = true;
        }
      }
      if (s.mothsLeft() === 0) { quiet++; if (quiet > 30) break; continue; }
      if (t > 1.5 && s.canLaunch() && s.maxSpeed() < 0.3) { quiet++; if (quiet > 20) break; } else quiet = 0;
    }
    return s;
  }

  function score(s, before) {
    const left = s.mothsLeft();
    let hp = 0;
    for (const m of s.moths) if (!m.dead) hp += Math.max(0, m.hp) + Math.max(0, m.armor || 0);
    return (before - left) * 10000 - hp * 50 + s.score * 0.01;
  }

  // Gierige Suche: Schuss für Schuss den besten Kandidaten nehmen.
  function solve(L, opts = {}) {
    const angles = opts.angles || (() => { const a = []; for (let d = -8; d <= 80; d += 4) a.push(d * deg); return a; })();
    const pows = opts.pows || [0.62, 0.78, 0.92, 1];
    const chk = settleCheck(L);
    let snap = chk.sim.snapshot();
    const ammo = L.socks.slice();
    const plan = [];
    let left = chk.sim.mothsLeft();
    for (let k = 0; k < ammo.length && left > 0; k++) {
      const type = B.SOCK_KEY[ammo[k]] || ammo[k];
      const skills = type === 'ringo' ? [null, 0.45, 0.8] : type === 'oma' ? [null, 0.55, 0.85, 1.15] : type === 'bumerang' ? [null, 0.6, 0.9, 1.2, 1.5, 1.8] : [null, 0.35, 0.6, 0.9, 'hit'];
      let best = null;
      for (const a of angles) for (const pw of pows) for (const sk of skills) {
        const s = runShot(snap, type, a, pw, sk);
        const sc = score(s, left);
        if (!best || sc > best.sc) best = { sc, s, a, pw, sk };
        if (s.mothsLeft() === 0) break;
      }
      plan.push({ type, ang: Math.round(best.a / deg), pow: best.pw, skill: best.sk, left: best.s.mothsLeft(), rest: best.s.moths.filter(m => !m.dead).map(m => m.t + '@' + m.body.getPosition().x.toFixed(1) + ',' + m.body.getPosition().y.toFixed(1)) });
      left = best.s.mothsLeft();
      snap = best.s.snapshot();
    }
    return { drift: chk.drift, alive: chk.alive, total: chk.total, solved: left === 0, shots: plan.length, plan };
  }

  return { settleCheck, runShot, solve };
})();
