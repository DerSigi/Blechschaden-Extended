# 24 neue Level in drei neuen Welten (je 8 – passt genau in die Monitorwand 4×2).
LEVELS_JS = r'''
    [
      // Logistikzentrum
      { n: "Anziehungskraft", s: "GGR", t: "Klick im Flug: Magnus bleibt stehen und zieht Stahl und Gegner an. Dann stößt er alles weg.", neu: "magnet", f(b) {
        b.q("blech", 15.5, 0, 1.1, 1.1);
        b.q("blech", 15.5, 1.1, 1.1, 1.1);
        b.m("klein", 17, 0);
        const y = b.haus(19.5, 0, 2.6, 1.6, "karton", "holz");
        b.m("klein", 19.5, 0);
        b.q("blech", 19.5, y, 1, 1);
        b.m("klein", 22.5, 0);
        b.q("blech", 23.8, 0, 1.1, 1.1);
        b.knopf(18, 6);
      } },
      { n: "Containerbrücke", s: "GSR", t: "Hängende Container fallen, wenn man sie anzieht oder die Ketten kappt.", f(b) {
        b.regal(19, 10, 10, 0.3);
        b.q("blech", 16, 5.5, 2.2, 1.2);
        b.seil(16, 9.7, 0, 0.6);
        b.q("blech", 21, 6, 2.2, 1.2);
        b.seil(21, 9.7, 0, 0.6);
        b.m("dick", 16, 0);
        b.m("klein", 21, 0);
        b.stein(18.5, 0, 0.6, 2.2);
        b.m("klein", 18.5, 2.2);
        b.haus(24.5, 0, 2.4, 1.5, "holz", "holz");
        b.m("hut", 24.5, 0);
        b.knopf(13.5, 8);
      } },
      { n: "Akkulager", s: "RGR", t: "Akkus sind aus Metall. Magnus mag Metall.", f(b) {
        b.regal(17, 2.5, 3.2);
        b.kugel(15.9, 2.5);
        b.m("klein", 17, 2.5);
        b.kugel(18.1, 2.5);
        b.regal(22, 4.5, 3.4);
        b.kugel(20.8, 4.5);
        b.m("dick", 22.1, 4.5);
        b.kugel(23.4, 4.5);
        b.m("klein", 19.5, 0);
        b.kugel(20.5, 0);
        b.kugel(24.1, 0);
        b.m("klein", 25.1, 0);
        b.knopf(19.5, 7.5);
      } },
      { n: "Hochregallager", s: "GSOR", f(b) {
        for (const y of [2.4, 4.8, 7.2]) b.regal(20, y, 6, 0.35);
        b.stein(23.2, 0, 0.6, 7.2);
        b.q("blech", 18.4, 2.4, 0.9, 0.9);
        b.m("klein", 20, 2.4);
        b.m("klein", 21.6, 2.4);
        b.q("holz", 17.6, 4.8, 0.4, 1.6);
        b.m("hut", 19.4, 4.8);
        b.q("blech", 21.2, 4.8, 0.9, 0.9);
        b.q("glas", 18.2, 7.2, 0.3, 1.3);
        b.m("dick", 20, 7.2);
        b.m("klein", 19, 0);
        b.q("karton", 21, 0, 1.2, 1.2);
        b.knopf(25.5, 3);
      } },
      { n: "Schwerlast", s: "OGOR", t: "Stahlträger sind schwer. Lass sie fallen.", f(b) {
        b.stein(14.6, 0, 0.5, 1.8);
        b.stein(17.6, 0, 0.5, 1.8);
        b.q("holz", 16.1, 1.8, 3.6, 0.45);
        b.m("dick", 16.1, 0);
        b.q("blech", 16.1, 2.25, 1, 1);
        b.stein(20.2, 0, 0.5, 2.4);
        b.stein(23.4, 0, 0.5, 2.4);
        b.q("blech", 21.8, 2.4, 3.8, 0.45);
        b.m("klein", 21.2, 0);
        b.m("klein", 22.5, 0);
        b.q("karton", 21.8, 2.85, 1, 1);
        b.m("klein", 21.8, 3.85);
        b.haus(25.6, 0, 2.2, 1.4, "karton", "holz");
        b.m("klein", 25.6, 0);
        b.knopf(18.9, 5.5);
      } },
      { n: "Gabelstapler", s: "GKS", t: "Die Hebebühnen fahren hoch und runter. Abwarten lohnt sich.", f(b) {
        b.m("dick", 18, b.regal(18, 3.5, 2.6, 0.4, "regal", 0, [0, 1.8, 5]));
        b.m("klein", 22.5, b.regal(22.5, 6, 2.4, 0.4, "regal", 0, [0, 2.2, 6, 2]));
        b.haus(15, 0, 2.3, 1.4, "holz", "karton");
        b.m("klein", 15, 0);
        b.haus(25.5, 0, 2.4, 1.5, "blech", "holz");
        b.m("hut", 25.5, 0);
        b.knopf(20.3, 9);
      } },
      { n: "Lieferkette", s: "GZR", f(b) {
        b.regal(19.5, 10, 12, 0.3);
        let y = b.schaukel("blech", 15.5, 4, 2.6, 9.7);
        b.m("klein", 15.5, y);
        y = b.schaukel("holz", 19.5, 5.5, 2.6, 9.7);
        b.m("dick", 19.5, y);
        y = b.schaukel("blech", 23.5, 3.6, 2.6, 9.7);
        b.m("klein", 23.2, y);
        b.m("klein", 21.5, 0);
        b.q("blech", 17.5, 0, 1, 1);
        b.knopf(19.5, 2.5);
      } },
      { n: "Inventur", s: "GSMOK", t: "Die Lagerleitung zählt alles doppelt. Auch Treffer.", boss: true, bp: "lagerleitung", f(b) {
        const y = b.haus(19.5, 0, 4.2, 2.8, "blech", "blech", 0.5);
        b.m("lagerleitung", 19.5, 0);
        b.haus(19.5, y, 2.8, 1.6, "glas", "holz");
        b.m("klein", 19.5, y);
        b.saeule(["blech", "karton"], 15.2, 0, 3, 1.1, 1.1);
        b.m("klein", 15.2, 3.3);
        b.turm(24.4, 0, 2, 2.2, 1.5, "holz", "blech", ["klein", "hut"]);
        b.kugel(17, 0);
        b.kugel(22, 0);
        b.knopf(12.5, 8.5);
      } }
    ],
    [
      // Forschungslabor
      { n: "Laborversuch", s: "LLR", t: "Klick im Flug: Lux schießt einen Laser dorthin, wo du hinklickst. Glas und Karton halten ihn nicht auf.", neu: "laser", f(b) {
        b.q("glas", 15, 0, 0.35, 2.6);
        b.m("klein", 16.2, 0);
        b.q("glas", 17.4, 0, 0.35, 2.6);
        b.q("karton", 16.2, 2.6, 2.8, 0.35);
        b.m("klein", 16.2, 2.95);
        b.q("glas", 20.5, 0, 0.35, 3);
        b.q("glas", 23.5, 0, 0.35, 3);
        b.q("glas", 22, 3, 3.4, 0.35);
        b.m("dick", 22, 0);
        b.m("klein", 22, 3.35);
        b.knopf(19, 6.5);
      } },
      { n: "Sperrzone", s: "LSL", t: "Über die Mauern hinweg, dann quer durchs Dach.", f(b) {
        b.stein(15.5, 0, 0.6, 3.5);
        b.m("klein", 17, 0);
        b.stein(18.5, 0, 0.6, 3.5);
        b.q("karton", 17, 3.5, 3.8, 0.35);
        b.stein(21, 0, 0.6, 3);
        b.stein(24.5, 0, 0.6, 3);
        b.q("glas", 22.75, 3, 4.1, 0.35);
        b.m("dick", 22, 0);
        b.m("klein", 23.6, 0);
        b.knopf(20, 7);
      } },
      { n: "Datentore", s: "LPR", t: "Durch das Tor und von oben rein.", neu: "portal", f(b) {
        b.stein(17, 0, 0.8, 9);
        b.regal(21.6, 9, 9.2, 0.4);
        b.portal(11, 5, 19.6, 7.5, -0.8);
        b.haus(22.4, 0, 2.6, 1.6, "glas", "karton");
        b.m("klein", 22.4, 0);
        b.m("klein", 22.4, 2);
        b.m("dick", 25, 0);
        b.stein(26.6, 0, 0.6, 9);
        b.knopf(24.8, 5.5);
      } },
      { n: "Ereignishorizont", s: "XXR", t: "Klick im Flug: Nullpunkt wird zum schwarzen Loch. Alles in der Nähe wird eingesaugt.", neu: "loch", f(b) {
        b.regal(18.5, 4, 2.4);
        b.m("klein", 18.5, 4);
        b.q("karton", 17.6, 4, 0.7, 0.7);
        b.regal(21.6, 2.5, 2.6);
        b.m("dick", 21.6, 2.5);
        b.regal(21.6, 6, 2.4);
        b.m("klein", 21.6, 6);
        b.q("karton", 22.5, 6, 0.7, 0.7);
        b.m("klein", 25, 0);
        b.q("karton", 24, 0, 0.8, 0.8);
        b.knopf(20, 9);
      } },
      { n: "Reinraum", s: "XLS", f(b) {
        const y = b.turm(19, 0, 2, 3, 1.6, "glas", "glas", ["dick", "klein"]);
        b.q("blech", 19, y, 3.4, 0.4);
        b.m("klein", 19, y + 0.4);
        b.regal(23.5, 9.5, 3, 0.3);
        b.o("blech", 23.5, 5.5, 0.6);
        b.seil(23.5, 9.2, 0, 0.55);
        b.m("hut", 23.5, 0);
        b.m("klein", 15, 0);
        b.knopf(16, 6.5);
      } },
      { n: "Teilchenbeschleuniger", s: "LXK", t: "Die Drohnen kreisen. Das Loch nicht.", f(b) {
        b.m("flatter", 17, 5, { path: [1.2, 1.2, 4] });
        b.m("flatter", 22, 5, { path: [1.2, 1.2, 4], ph: 3 });
        b.m("flatter", 19.5, 8, { path: [1.6, 0.4, 3.5], ph: 1.5 });
        b.haus(19.5, 0, 3, 1.6, "blech", "glas");
        b.m("dick", 19.5, 0);
        b.kugel(17, 0);
        b.kugel(22, 0);
        b.knopf(19.5, 3.8);
      } },
      { n: "Sicherheitsstufe 3", s: "XLGO", f(b) {
        b.q("blech", 15, 0, 0.6, 3.2);
        b.q("blech", 19, 0, 0.6, 3.2);
        b.q("blech", 17, 3.2, 4.6, 0.5);
        b.m("hut", 16.2, 0);
        b.m("hut", 17.8, 0);
        b.q("blech", 17, 3.7, 1, 1);
        b.stein(21.5, 0, 0.5, 2);
        b.stein(24.5, 0, 0.5, 2);
        b.q("glas", 23, 2, 3.4, 0.35);
        b.m("dick", 23, 0);
        b.m("klein", 23, 2.35);
        b.kugel(26, 0);
        b.m("klein", 27, 0);
        b.knopf(17, 7.5);
      } },
      { n: "Versuchsreihe", s: "LXGSPR", t: "Die Laborleitung trägt Schutzpanzer und wechselt ständig den Platz.", boss: true, bp: "laborleitung", f(b) {
        b.m("laborleitung", 19, 7.2, { path: [1.5, 0.7, 5], perches: [[24.5, 5.5], [15, 6.2], [21, 9]] });
        b.haus(15.5, 0, 2.4, 1.6, "glas", "blech");
        b.m("klein", 15.5, 0);
        b.turm(21, 0, 2, 2.4, 1.6, "glas", "holz", ["klein", "hut"]);
        b.haus(25.5, 0, 2.4, 1.6, "blech", "holz");
        b.m("dick", 25.5, 0);
        b.knopf(12.5, 8.8);
      } }
    ],
    [
      // Konzernzentrale
      { n: "Rückholaktion", s: "BBR", t: "Klick im Flug: Kurve dreht um und fliegt zurück. So kommst du unter das Vordach.", neu: "bumerang", f(b) {
        b.stein(16.6, 0, 0.7, 6.5);
        b.regal(19.6, 3.6, 5.4, 0.35);
        b.m("klein", 18.4, 0);
        b.m("klein", 20.4, 0);
        b.haus(25.5, 0, 2.4, 1.5, "karton", "holz");
        b.m("klein", 25.5, 0);
        b.knopf(23.5, 6);
      } },
      { n: "Gegenwind", s: "BPR", t: "Der Wind bläst dir ins Gesicht. Kurve nutzt ihn auf dem Rückweg.", f(b) {
        b.wind(-3);
        b.turm(17, 0, 3, 2.4, 1.5, "karton", "holz", ["klein", "", "dick"]);
        b.haus(22.5, 0, 2.6, 1.7, "glas", "holz");
        b.m("klein", 22.5, 0);
        b.m("flatter", 25, 6, { path: [0.6, 1, 4] });
        b.knopf(20, 8);
      } },
      { n: "Landeplatz", s: "SBG", f(b) {
        b.regal(20, 5.5, 6, 0.5);
        b.q("blech", 18.2, 5.5, 1, 1);
        b.m("dick", 19.6, 5.5);
        b.q("holz", 21, 5.5, 0.4, 1.6);
        b.m("klein", 22.2, 5.5);
        b.m("klein", 20, 0);
        b.m("hut", 22, 0);
        b.q("karton", 18, 0, 1.2, 1.2);
        b.knopf(26, 4);
      } },
      { n: "Glasfassade", s: "LZB", f(b) {
        const y = b.turm(20, 0, 4, 2.6, 1.5, "glas", ["glas", "holz"], ["klein", "dick", "", "klein"]);
        b.m("klein", 20, y);
        b.haus(24.5, 0, 2, 1.3, "glas", "glas");
        b.m("klein", 24.5, 0);
        b.knopf(16, 7);
      } },
      { n: "Aufzugschacht", s: "XBO", t: "Zwei Aufzüge, zwei Schächte, eine Abkürzung von oben.", f(b) {
        for (const x of [15.3, 18.7, 20.8, 24.2]) b.stein(x, 0, 0.4, 8);
        b.m("klein", 17, b.regal(17, 3, 2.8, 0.35, "regal", 0, [0, 2, 5]));
        b.m("dick", 22.5, b.regal(22.5, 5, 2.8, 0.35, "regal", 0, [0, 2.2, 6, 2]));
        b.kugel(22.5, 0);
        b.m("klein", 26.5, 0);
        b.knopf(19.75, 9.5);
      } },
      { n: "Vordach", s: "BGLB", f(b) {
        b.turm(17, 0, 2, 2.6, 1.6, "holz", ["holz", "karton"], ["dick", "klein"]);
        b.stein(21, 0, 0.6, 4.5);
        b.regal(23.5, 4.5, 5.6, 0.35);
        b.m("klein", 22.6, 0);
        b.m("klein", 24.4, 0);
        b.q("glas", 25.8, 0, 0.35, 2);
        b.m("klein", 24.6, 4.5);
        b.knopf(26.5, 7.5);
      } },
      { n: "Dachterrasse", s: "BXLS", f(b) {
        b.wind(2.5);
        b.m("flatter", 16, 7, { path: [1, 0.6, 4] });
        b.m("flatter", 24, 8, { path: [1.4, 0.8, 5], ph: 2 });
        const y = b.turm(20.5, 0, 2, 3, 1.7, "glas", "holz", ["dick", "klein"]);
        b.d("karton", 20.5, y, 3.2, 1.1);
        b.haus(25.5, 0, 2.2, 1.4, "blech", "holz");
        b.m("hut", 25.5, 0);
        b.kugel(23, 0);
        b.knopf(13, 9);
      } },
      { n: "Hauptversammlung", s: "BLXGSPK", t: "Der Vorstand. Ganz oben. Ziemlich zäh. Alle Roboter an Bord!", boss: true, bp: "vorstand", f(b) {
        b.m("vorstand", 19.5, 8.6, { path: [2, 0.8, 5.5], perches: [[25, 6.2], [14.5, 7.2], [20.5, 5.6], [24, 9.4]] });
        b.turm(15.5, 0, 2, 2.4, 1.5, "holz", "blech", ["klein", "hut"]);
        b.haus(20.5, 0, 3.2, 1.8, "blech", "blech");
        b.m("dick", 20.5, 0);
        b.turm(25.5, 0, 2, 2.4, 1.5, "glas", "holz", ["klein", "klein"]);
        b.kugel(18, 0);
        b.kugel(23, 0);
        b.knopf(12, 6);
      } }
    ]
'''

PAR_NEW = {
    "7-1": 2, "7-2": 2, "7-3": 2, "7-4": 3, "7-5": 3, "7-6": 3, "7-7": 2, "7-8": 4,
    "8-1": 2, "8-2": 2, "8-3": 2, "8-4": 2, "8-5": 2, "8-6": 2, "8-7": 3, "8-8": 5,
    "9-1": 2, "9-2": 2, "9-3": 2, "9-4": 2, "9-5": 2, "9-6": 3, "9-7": 3, "9-8": 6,
}


def apply(p):
    p.sub('''        b.knopf(12, 6.8);
      } }
    ]
  ];
  var LEVELS = L2.map(''', '''        b.knopf(12, 6.8);
      } }
    ],''' + LEVELS_JS + '''  ];
  var LEVELS = L2.map(''') if p.s.count('''        b.knopf(12, 6.8);
      } }
    ]
  ];
  var LEVELS = L2.map(''') == 1 else _fallback(p)
    extra = ', '.join(f'"{k}": {v}' for k, v in PAR_NEW.items())
    p.sub('"6-7": 5 };', '"6-7": 5, ' + extra + ' };')


def _fallback(p):
    # Ende der Levelliste allgemein finden
    i = p.s.index('  var LEVELS = L2.map(')
    j = p.s.rindex('\n    ]\n  ];', 0, i)
    p.s = p.s[:j] + '\n    ],' + LEVELS_JS + '  ];' + p.s[j + len('\n    ]\n  ];'):]
