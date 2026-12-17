# Testzugang: nur mit ?test=1 in der Adresse werden interne Teile für automatische Prüfungen freigegeben.
def apply(p):
    p.sub('''  (async () => {
    try {
      await Promise.race([Promise.all(''', '''  if (/[?&]test=1/.test(location.search)) window.__bs = { Sim, B2, LEVELS, WORLDS, SOCKS, SOCK_ORDER, SOCK_KEY, MOTHS, MATS, DIFF, PAR, S, buildLevel, mitStufe, genLevel, rate, parOf, predict: typeof predict === "function" ? predict : null, SLING, PULL_MAX, GRAVITY, DT };
  (async () => {
    try {
      await Promise.race([Promise.all(''')
