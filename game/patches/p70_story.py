# Geschichte nach den neuen Bossen, neue Abzeichen, Zähler für Laser und schwarzes Loch.
def apply(p):
    # Finale bleibt Welt 6; danach geht es in die Tochterfirmen
    p.sub('''    w6: [''', '''    w7: [{ t: "Die Lagerleitung hat endlich Inventur gemacht: alles kaputt. Im Frachtbrief steht die nächste Adresse – das Forschungslabor.", f: feier("magnet", ["ringo", "oma"], "lager", 4, "lagerleitung", "LABOR") }],
    w8: [{ t: "Versuch beendet. Die Laborleitung schreibt gerade an ihrem Abschlussbericht: „Roboter gewinnen.“ Nächster Halt: die Konzernzentrale.", f: feier("laser", ["loch", "polly"], "server", 4, "laborleitung", "ZENTRALE") }],
    w9: [{ t: "Der Vorstand ist abgesetzt. Ab heute wird hier repariert statt ersetzt. Feierabend für alle – außer für die Nachtschicht.", f: feier("ringo", ["bumerang", "magnet"], "dach", 8, "vorstand", "FEIERABEND") }],
    w6: [''')

    # Abzeichen
    p.sub('''    ["b6", "Stecker gezogen", "Besiege den Direktor."],''', '''    ["b6", "Stecker gezogen", "Besiege den Direktor."],
    ["b7", "Inventur abgeschlossen", "Besiege die Lagerleitung."],
    ["b8", "Versuch beendet", "Besiege die Laborleitung."],
    ["b9", "Feierabend", "Besiege den Vorstand."],
    ["laser", "Durchblick", "Triff fünf Ziele mit einem Laserstrahl."],
    ["loch", "Ereignishorizont", "Erwische vier Gegner mit einem schwarzen Loch."],
    ["rang10", "Aufgestiegen", "Erreiche Rang 10."],
    ["rang30", "Unkaputtbar", "Erreiche den höchsten Rang."],''')
    p.sub('''    ["g42", "Festgezogen", "Finde alle 42 Goldschrauben."],''', '''    ["g42", "Festgezogen", "Finde 42 Goldschrauben."],
    [`g${COUNT}`, "Goldgrube", `Finde alle ${COUNT} Goldschrauben.`],''')
    p.sub('''    ["k126", "Getriebe komplett", "Sammle alle 126 Zahnräder."],''', '''    ["k126", "Getriebe komplett", "Sammle 126 Zahnräder."],
    [`k${PIN_MAX}`, "Uhrwerk", `Sammle alle ${PIN_MAX} Zahnräder.`],''')
    p.sub('''      for (const n of [10, 25, COUNT]) if (g >= n) this.give("g" + n);
      for (const n of [30, 80, PIN_MAX]) if (k >= n) this.give("k" + n);''', '''      for (const n of [10, 25, 42, COUNT]) if (g >= n) this.give("g" + n);
      for (const n of [30, 80, 126, PIN_MAX]) if (k >= n) this.give("k" + n);''')

    # Zähler
    p.sub('''        case "zap":
          if (d.n >= 5) this.give("strom");
          break;''', '''        case "zap":
          if (d.n >= 5) this.give("strom");
          break;
        case "laser":
          if (d.n >= 5) this.give("laser");
          break;''')
    p.sub('''          if (d.src === "wolke" && ++st.mief >= 10) this.give("gas");''', '''          if (d.src === "wolke" && ++st.mief >= 10) this.give("gas");
          if (d.src === "loch" && (this.shot.loch = (this.shot.loch || 0) + 1) >= 4) this.give("loch");''')
