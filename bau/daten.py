"""Inhalte der Raid-Prep Hyjal Summit (Version 3). Nur Daten, keine Logik.

Quellen: Video 1 = Durchlauf der Gilde Progress (Shindigg, 10.12.2026), Video 2 = Progress-Guide (Jampanos, 12.12.2026),
dazu Guides mit Kill-Daten (forg.gg, umbralmarket.com, classicwowforever.com) und Kill-Zahlen von wowforeverprogress.com.
"""

VIDEO = "https://youtu.be/itCVJvogAM0?t=%d"
VIDEO2 = "https://youtu.be/de8iFcsMWbM?t=%d"

KLASSEN = [
    ("krieger", "Krieger", "#C79C6E"), ("paladin", "Paladin", "#F58CBA"), ("jaeger", "Jäger", "#ABD473"),
    ("schurke", "Schurke", "#FFF569"), ("priester", "Priester", "#FFFFFF"), ("schamane", "Schamane", "#3D9BFF"),
    ("magier", "Magier", "#69CCF0"), ("hexer", "Hexenmeister", "#A99BE0"), ("druide", "Druide", "#FF7D0A"),
]
ROLLEN = [("tank", "Tank", "var(--tank)"), ("heil", "Heiler", "var(--heil)"),
          ("nah", "Nahkampf", "var(--nah)"), ("fern", "Fernkampf", "var(--fern)")]

# Reihenfolge der Bosskarten auf der Seite: zuerst der Plan für heute Abend
GRUPPEN = [
    ("heute", "Heute Abend dran",
     "Plan des Raidleads: Start beim Basilisk (Gharalis), dann die Banshee (Kathris), danach Time-Lost Battalion und Anara.",
     ["gharalis", "kathris", "battalion", "anara"]),
    ("danach", "Danach, wenn Zeit bleibt",
     "Die übrigen Bosse aus dem Osten und dem Süden.",
     ["sylvestris", "minderel", "stillwind"]),
    ("offen", "Heute nicht im Plan",
     "Bandalar, Old Gloomlurker und Ancient of Decay. Zum Nachlesen und für die nächste Raid-ID.",
     ["bandalar", "gloomlurker", "decay"]),
    ("schluss", "Schluss: erst nach allen drei Flügeln",
     "Öffnet erst, wenn alle drei Flügel fertig sind. Der Council ist laut Progress-Guide mit Abstand der komplizierteste Kampf.",
     ["council", "nythus", "wildking"]),
]

# Gilden mit Kill je Boss (wowforeverprogress.com)
KILLS_STAND = "13.12.2026, 17:53 Uhr"
KILLS = {
    "bandalar": 1711, "gloomlurker": 1411, "gharalis": 1145, "kathris": 543,
    "decay": 1297, "battalion": 936, "sylvestris": 652,
    "anara": 463, "minderel": 308, "stillwind": 159,
    "council": 79, "nythus": 66, "wildking": 23,
}

BOSSE = {}

BOSSE["gharalis"] = {
    "name": "Gharalis the Abyssal", "alias": "der Basilisk", "ort": "Norden · The Undergrove", "t": 290, "t2": 959,
    "bild": "gharalis", "extra": "perlen",
    "kurz": "Erst lockt ihr das Krokodil mit drei Perlen aus dem Wasser. Dann tankt ihr es, bis es stirbt. Aus der Leiche steigt der Geist Kathris: Bringt ihn in 30 Sekunden unter 40 %, dann ist der Kampf vorbei.",
    "merk": [
        ("wasser", "Grüner Debuff? Ab ins Wasser.", "Reeking Miasma trifft etwa alle 15 bis 20 Sekunden drei Spieler und schadet auch allen Nachbarn. Entfernen geht nicht: kurz ins Wasser, abwaschen, zurück. Blubbert das Wasser: sofort raus."),
        ("boden", "Violette Fläche? Nicht hinein.", "Rotting Spit legt etwa alle 15 bis 20 Sekunden eine Säurefläche. Stören die Flächen den Nahkampf, zieht der Tank das Krokodil ein Stück weiter."),
        ("ziel", "Geist da? Alle drauf.", "Bei 0 % fliegt Kathris in die Mitte der Plattform und ist 30 Sekunden angreifbar. Unter 40 % in dieser Zeit: Kampf vorbei. Sonst steht das Krokodil wieder auf."),
    ],
    "sehen": [
        ("ring", "#7dff8a", "Debuff Reeking Miasma auf dir", "Raus aus der Gruppe und ins Wasser"),
        ("wirbel", "#a06be0", "Violette Säurefläche am Boden", "Nicht hineinstellen"),
        ("geist", "#e8ecff", "Weißlicher Geist fliegt in die Mitte", "Ziel wechseln, voller Schaden"),
        ("welle", "#ff6b5e", "Boiling Scream", "Heiler: Cooldown. Das ist der Hauptschaden"),
        ("blase", "#9fd4ff", "Das Wasser blubbert", "Sofort raus aus dem Wasser"),
    ],
    "rollen": {
        "tank": ["m:Zwei Tanks. Vicious Bite trifft etwa alle 20 Sekunden (9.841 Schaden plus Blutung): danach spottet der andere Tank.",
                 "m:Stören die Säureflächen den Nahkampf, das Krokodil ein Stück weiterziehen.",
                 "m:Kathris haut nur auf den Tank: Ein Tank nimmt sie in der Mitte der Plattform auf.",
                 "l:Den Kopf nicht zur Gruppe drehen: Die Säure landet laut Durchlauf-Video vor dem Krokodil."],
        "heil": ["m:Vier bis fünf Heiler.",
                 "m:Boiling Scream kommt direkt nach dem ersten Spit und immer wieder, sobald der alte Debuff ausläuft: Treffer auf alle plus Schaden über Zeit. Cooldowns einteilen.",
                 "m:Spieler mit Miasma und ihre Nachbarn im Blick behalten, bis sie aus dem Wasser kommen.",
                 "l:Reeking Miasma nicht entfernen wollen, das geht nicht."],
        "nah": ["m:Seitlich oder hinter dem Krokodil stehen, die Säure landet vorn.",
                "m:Mit Miasma sofort ins Wasser. Gerade du stehst nah an anderen.",
                "m:Kommt der Geist, sofort das Ziel wechseln.",
                "l:Nicht in die violetten Flächen, nicht vor den Kopf."],
        "fern": ["m:Kommt der Geist, voller Schaden auf ihn.",
                 "m:Jäger: Pets ziehen beim Perlenholen die Fische weg.",
                 "m:Beim Ausweichen auf den Rand achten: Wer ins Wasser fällt, macht keinen Schaden, bis er wieder oben ist.",
                 "l:Nicht in die violetten Flächen."],
    },
    "klassen": {
        "krieger": "Als Tank: nach jedem Vicious Bite abspotten lassen, die Blutung läuft 20 Sekunden.",
        "paladin": "Reeking Miasma kannst du nicht entfernen. Spar das Mana für Boiling Scream.",
        "jaeger": "Dein Pet zieht vor dem Kampf einen Fischschwarm weit weg. Ohne Jäger-Pets ist das Perlenholen kaum machbar.",
        "schurke": "Nicht nach den Perlen schleichen: Die Fische sehen dich. Adrenaline Rush und Blade Flurry fürs Geist-Fenster aufheben.",
        "priester": "Reeking Miasma kannst du nicht entfernen. Gruppenheilung für Boiling Scream aufheben.",
        "schamane": "Naturwiderstands-Totem stellen. Kettenheilung nach jedem Boiling Scream.",
        "magier": "Deine stärksten Zauber gehören ins Geist-Fenster.",
        "hexer": "Deine stärksten Zauber gehören ins Geist-Fenster. Gesundheitssteine helfen gegen den Dauerschaden.",
        "druide": "Heilung über Zeit vor jedem Boiling Scream auf die Gruppe. Reeking Miasma kannst du nicht entfernen.",
    },
    "detail": """
<h4>Vorher: Krokodil rufen</h4>
<ol>
<li>Gharalis ist anfangs nicht angreifbar. Drei Pearls of Elune liegen im Wasser rund um die Plattform. Auf der Plattform stehen die Ständer, auf einem liegt schon eine Perle.</li>
<li>Fische nicht bekämpfen: Sie kommen in Vierergruppen und töten einen Tank in Sekunden. Jäger-Pets ziehen sie weit weg.</li>
<li>Eine Perle hält etwa eine Minute. Drei Läufer gehen gleichzeitig los, nicht nacheinander.</li>
<li>Schleichen ist unzuverlässig, die Fische sehen Verstohlene.</li>
</ol>
<h4>Ablauf im Kampf</h4>
<ol>
<li><b>Rotting Spit</b> zum ersten Mal nach etwa 9 Sekunden, dann etwa alle 15 bis 20 Sekunden. Die Fläche macht 843 bis 1.031 Naturschaden pro Sekunde.</li>
<li><b>Boiling Scream</b> direkt danach: Treffer auf alle, dann Schaden über Zeit. Nicht unterbrechbar, nicht entfernbar. Das ist der Hauptschaden, seit dem Hotfix vom 10.12. etwas schwächer.</li>
<li><b>Geist:</b> Bei 0 % fliegt Kathris in die Mitte, haut nur den Tank und ist 30 Sekunden angreifbar.</li>
<li>Unter 40 % in dieser Zeit: Sie flieht mit <b>Piercing Wail</b> (8 Sekunden Betäubung auf alle) und wird zum nächsten Boss. Der Kampf ist gewonnen.</li>
<li>Nicht geschafft: Sie fährt in die Leiche, das Krokodil steht wieder auf und hat Unstable Possession (macht 5 % mehr Schaden, nimmt 20 % mehr). Schaden auf Kathris bleibt erhalten.</li>
</ol>
<p class="unsicher">Die meisten Raids brauchten am ersten Abend zwei Geist-Fenster. Zwei Guides heben Tränke und Cooldowns für den zweiten Krokodil-Durchgang auf. Ob der Tank das Krokodil laufend im Kreis zieht oder nur bei Bedarf weiter, beschreiben die Quellen verschieden. Die Lage der Perlen-Ständer ist auf den Standbildern nicht zu erkennen, im Bild schematisch.</p>
""",
}

BOSSE["kathris"] = {
    "name": "Kathris the Haunted", "alias": "die Banshee", "ort": "Norden · The Undergrove", "t": 610, "t2": 1067,
    "bild": "kathris",
    "kurz": "Der Kampf startet mit Kathris bei 40 % Leben. Bei 30, 20 und 10 % kommt Soul Tether mit einer Welle Seelenklone: erst 5, dann 8, dann 10. Die ersten zwei Wellen tötet ihr, bei der dritten brennt ihr den Boss.",
    "merk": [
        ("kick", "Shriek IMMER kicken.", "Mindestens zwei feste Unterbrecher. Geht ein Shriek durch, ist der ganze Raid stumm und verflucht. Tortured Mind ist ein Fluch: mehrere Entflucher einteilen."),
        ("sammeln", "Soul Rip? In deinen Sektor.", "Drei Sektoren, einer je Welle. Alle Markierten laufen gemeinsam hin und stehen nah, aber nicht aufeinander. Niemand entfernt Soul Rip."),
        ("ziel", "Welle 3: Boss brennen.", "Welle 1 und 2 tötet ihr, bevor sie den Boss erreichen. Welle 3 entsteht weit draußen, wird betäubt, und alle hauen auf den Boss."),
    ],
    "sehen": [
        ("cast", "#c9a6ff", "Der Boss zaubert Shriek", "Kicken, wer dran ist"),
        ("ring", "#c9a6ff", "Debuff Soul Rip auf dir", "In den angesagten Sektor, locker nebeneinander"),
        ("geist", "#e8ecff", "Klone laufen zum Boss", "Welle 1 und 2 töten, Welle 3 betäuben"),
        ("kreis", "#5fd39a", "Der Boss springt in die Mitte und kanalisiert", "Nahkampf: an den äußersten Rand der Trefferbox"),
        ("ring", "#a06be0", "Fluch Tortured Mind", "Sofort entfluchen"),
    ],
    "rollen": {
        "tank": ["m:Zwei Tanks, Wechsel nach jedem Shrouding Bolt.",
                 "m:Vor jedem Soul Tether den Boss 15 bis 20 Meter in den Sektor dieser Welle ziehen. Beim Tether springt er in die Mitte des Raums.",
                 "m:Der freie Tank hilft, die Seelen zu binden.",
                 "l:Den Boss nicht vor der nächsten Schwelle verschieben, wenn der Raid noch nicht steht."],
        "heil": ["m:Drei bis vier Heiler.",
                 "m:Tortured Mind sofort entfernen. Laut Progress-Guide ein Fluch (Magier, Druiden).",
                 "m:Heil-Cooldowns für Haunt: Schaden auf alle, 5 Sekunden lang.",
                 "m:Fear Ward und Tremor Totem gegen die Furcht.",
                 "l:Soul Rip NIE entfernen. Das schadet dir und ruft ein weiteres Add."],
        "nah": ["m:Kicks in fester Reihenfolge, niemand kickt doppelt.",
                "m:Beim Soul Tether an den äußersten Rand der Trefferbox, sonst Furcht.",
                "m:Welle 1 und 2: Seelen cleaven, sobald sie nah beieinander sind.",
                "m:Welle 3: nur noch der Boss.",
                "l:Mit Soul Rip nicht auf andere Markierte stellen: Fractured Soul trifft auch Nachbarn."],
        "fern": ["m:Flächenschaden auf Welle 1 und 2, bevor sie den Boss erreichen.",
                 "m:Mit Soul Rip in den angesagten Sektor, nah an den anderen, aber nicht aufeinander.",
                 "m:Welle 3: alles auf den Boss.",
                 "l:Seelen nicht einzeln jagen."],
    },
    "klassen": {
        "krieger": "Pummel gehört in die Kick-Liste. Als Tank: Wechsel nach jedem Shrouding Bolt.",
        "paladin": "Holy Wrath ist laut Progress-Guide das beste Mittel: Er betäubt die Seelen auf einmal, wenn sie nah beieinander laufen. Bei Welle 3 so viele wie möglich erwischen.",
        "jaeger": "Multi-Shot und Volley auf Welle 1 und 2.",
        "schurke": "Kick auf Shriek hat Vorrang. Blade Flurry auf die Seelen. Auf dem Weg: Sap auf die Humanoiden.",
        "priester": "Soul Rip nie entfernen. Fear Ward hilft gegen die Furcht. Mind Soothe hilft, Trash zu umgehen.",
        "schamane": "Earth Shock gehört in die Kick-Liste. Tremor Totem gegen die Furcht.",
        "magier": "Counterspell in die Kick-Liste, Tortured Mind entfluchen, Flächenschaden auf die Seelen.",
        "hexer": "Flächenschaden auf Welle 1 und 2. Bei Welle 3 alles auf den Boss.",
        "druide": "Tortured Mind entfluchen.",
    },
    "detail": """
<h4>Ablauf</h4>
<ol>
<li>Vorher drei Sektoren im Raum festlegen und markieren, einen je Welle.</li>
<li><b>Soul Tether</b> kommt bei 30, 20 und 10 % Leben. Der Raid kann Schaden zurückhalten, bis Boss und Spieler stehen.</li>
<li>Vor jedem Tether zieht der Tank den Boss 15 bis 20 Meter in den Sektor der Welle. Beim Tether springt der Boss in die Mitte und kanalisiert 30 Sekunden.</li>
<li><b>Soul Rip:</b> Die Markierten stehen so nah, dass ihre Seelen in Cleave-Reichweite entstehen, aber nicht aufeinander (Fractured Soul trifft Nachbarn).</li>
<li>Die Seelen erst etwas laufen lassen, bis sie dicht beieinander sind, dann betäuben und mit Flächenschaden töten. Verlangsamen wirkt nicht.</li>
<li><b>Welle 3:</b> Die 10 Seelen so weit wie möglich von der Mitte entstehen lassen, eng zusammen, damit Betäubungen alle treffen. Dann alle auf den Boss.</li>
<li>Reicht der Schaden nicht: Bei rund 10,5 % Schaden zurückhalten und den Boss erst während Haunt unter 10 % bringen. Haunt verzögert die dritte Welle, das bringt ein paar Prozent.</li>
</ol>
<h4>Trash auf dem Weg</h4>
<ol>
<li>Humanoiden-Gruppen lassen sich mit Sap (mehrere Schurken) und Mind Soothe umgehen.</li>
<li>Vorsicht bei der letzten Gruppe: Nach dem Kill erscheint dort ein Vogel zum Hinausfliegen. Wer aufsteigt, zieht die ausgelassene Gruppe.</li>
</ol>
<p class="unsicher">Jede Seele, die den Boss erreicht, legt Malady auf alle: 625 Schattenschaden pro Sekunde für 5 Sekunden, stapelnd. Die dritte Welle zählen die Quellen mit 10, 11 oder 12 Seelen. Tortured Mind: Progress-Guide sagt Fluch, ein anderer Guide Magie, also beide Entferner bereithalten. Seelen betäuben: zwei Videos und ein Guide sagen ja, ein Guide sagt wahrscheinlich nicht. Welle 3: Beide Videos und der Mobalytics-Guide raten, die Seelen zu betäuben und den Boss zu brennen. Der Guide von forg.gg rät das Gegenteil (erst alle Seelen töten), dort verloren zwei Raids beim Durchdrücken rund zehn Spieler. Der Raidlead entscheidet.</p>
""",
}

BOSSE["battalion"] = {
    "name": "Time-Lost Battalion", "ort": "Osten · Verdant Labyrinth", "t": 1761, "t2": 249,
    "bild": "battalion", "bildtitel": "So läuft es (Lebensbalken der drei Bosse, drei Schritte in Schleife)",
    "kurz": "Drei Bosse lösen sich ab: Dämonenjäger Vaelorian, Riese Basaltus und Feendrache Astraea. Fällt der aktive Boss auf rund 50 %, kommt der nächste dazu, bei 35 % geht der alte raus. Nach einer Runde stirbt einer nach dem anderen.",
    "merk": [
        ("wechsel", "Erst auf 35 %, DANN wechseln.", "Kommt der nächste Boss, nimmt ihn sofort der zweite Tank. Alle anderen bleiben auf dem alten, bis er bei 35 % rausgeht."),
        ("raus", "Basaltus schaut dich an? Seitlich weg.", "Boulder Toss tötet mit einem Treffer. Sobald er sich zu dir dreht und zaubert, zur Seite laufen."),
        ("adds", "Kleine Adds sofort töten.", "Mit jedem neuen Boss und ab und zu dazwischen erscheinen kleine, schwache Adds. Sofort umschwenken und wegmachen."),
    ],
    "sehen": [
        ("flaeche", "#ff8a3c", "Feuer unter dem Tank (Fiery Brand)", "Tank läuft weiter, niemand steht drin"),
        ("kegel", "#ff6b5e", "Basaltus dreht sich zu dir und zaubert", "Sofort seitlich weg"),
        ("ring", "#7dff8a", "Fel Kindle auf jemandem", "Sofort entfernen (Magie)"),
        ("wirbel", "#e04fc0", "Arcane Bloom auf dir", "Weit raus und dort hochgehen"),
        ("ring", "#5aa7ff", "Astraea hat einen Schild (Prismatic Aegis)", "Schild schnell zerschlagen, er schadet allen"),
    ],
    "rollen": {
        "tank": ["m:Vaelorian Richtung Eingang ziehen. Mit Fiery Brand weiterlaufen, damit das Feuer nicht unter dir liegt.",
                 "m:Zweiter Tank: Basaltus sofort aufnehmen, wenn er aktiv wird. Er ist schnell und tötet einen Heiler mit einem Schlag.",
                 "m:Astraea: Phasic Rend nie über zwei Stapel kommen lassen, vorher wechseln.",
                 "m:Runde zwei: Vaelorian kommt zurück und rennt zu einem Heiler. Sofort spotten.",
                 "l:Basaltus nie zum Raid drehen."],
        "heil": ["m:Fel Kindle sofort entfernen (Magie: Priester und Paladine).",
                 "m:Bei Metamorphosis verteilt stehen, Chaotic Attack trifft sonst viele.",
                 "m:Solange Astraeas Schild steht, schadet er allen: Gruppenheilung.",
                 "l:Nie in Blickrichtung von Basaltus stehen."],
        "nah": ["m:Immer erst den alten Boss auf 35 % drücken, dann wechseln.",
                "m:Kleine Adds sofort mitnehmen.",
                "l:Nie vor Basaltus stehen, nie im Feuer."],
        "fern": ["m:Locker verteilen, vor allem bei Metamorphosis.",
                 "m:Mit Arcane Bloom weit weg vom Raid hochgehen, sonst bleibt eine Fläche im Raid.",
                 "m:Prismatic Aegis: Schaden auf den Schild.",
                 "l:Nicht in Blickrichtung von Basaltus stehen."],
    },
    "klassen": {
        "krieger": "Tanks haben hier viel zu tun: Wer keinen Boss hat, nimmt die kleinen Adds.",
        "paladin": "Fel Kindle ist Magie: sofort entfernen.",
        "jaeger": "Multi-Shot auf die kleinen Adds.",
        "schurke": "Blade Flurry, wenn Adds am Boss stehen. Nie vor Basaltus.",
        "priester": "Fel Kindle ist Magie: sofort entfernen. Gruppenheilung, solange Astraeas Schild steht.",
        "schamane": "Kettenheilung, wenn Basaltus alle hochwirft.",
        "magier": "Flächenschaden auf die kleinen Adds. Mit Arcane Bloom: Blinzeln bringt dich schnell raus.",
        "hexer": "Flächenschaden auf die kleinen Adds.",
        "druide": "Als Bär nimmst du einen der Bosse oder die Adds.",
    },
    "detail": """
<h4>Ablauf</h4>
<ol>
<li><b>Vaelorian</b> (Dämonenjäger): Fiery Brand auf dem Tank legt Feuer, Fel Kindle auf Spielern, Metamorphosis mit Chaotic Attack auf alle.</li>
<li>Bei rund 50 % wird <b>Basaltus</b> aktiv. Vaelorian wird bis 35 % weitergeschlagen und geht dann raus.</li>
<li><b>Basaltus</b> wirft ab und zu Spieler hoch. Boulder Toss in Blickrichtung tötet.</li>
<li>Bei rund 50 % wird <b>Astraea</b> aktiv: Phasic Rend auf dem Tank, Arcane Bloom auf Spielern, Prismatic Aegis als Schild.</li>
<li>Bei Astraea 50 % kommt Vaelorian zurück, Astraea geht bei 35 % raus. Danach stirbt einer nach dem anderen, nie zwei gleichzeitig.</li>
</ol>
<p class="unsicher">Wann der nächste Boss kommt: Progress-Guide 50 %, Durchlauf-Video und ein Guide 40 bis 45 %. Ein Guide rechnet mit vier Tanks, der Progress-Guide kommt mit zwei aus. Seit dem Hotfix vom 10.12. sind Chaotic Attack und Phasic Rend 10 % schwächer. Trash danach: Howling Matriarch sofort aufnehmen und vom Raid wegdrehen. Vorher im Flügel Infernals auseinanderziehen, damit der Nahkampf nicht verbrennt.</p>
""",
}

BOSSE["anara"] = {
    "name": "Anara Chillwind", "ort": "Süden · Southern Peaks", "t": 918, "t2": 505,
    "bild": "anara",
    "kurz": "Am ersten Abend der Boss mit den meisten Wipes. Zwei Phasen im Wechsel: Lunar mit Markierten und Sternenregen, Umbral mit schwarzen Löchern und Singularity in der Mitte. Wer mitläuft und sauber entfernt, überlebt. Seit Donnerstag deutlich abgeschwächt.",
    "merk": [
        ("rand", "Lunar Mark? Raus, dann entfernen.", "Fünf Spieler (seit dem Hotfix vom 11.12.) laufen im Uhrzeigersinn aus dem Raid und werden draußen entfernt. Die Marke schadet mehr als der Stern, der liegen bleibt: schnell raus, schnell weg damit."),
        ("links", "Nach Starfall: alle weiter.", "Sobald Starfall fertig gezaubert ist, rotiert der ganze Raid gegen den Uhrzeigersinn. Großzügig laufen: Wer stehen bleibt, bekommt einen Stern. Die Richtung sagt der Raidlead an, Hauptsache alle gleich."),
        ("mitte", "Singularity: raus aus der Mitte.", "Der Boss springt in die Mitte. Dort nicht stehen, wenn der Zauber endet. Danach kommen gleich neue Marken: Gesundheitssteine und Heiltränke bereit."),
    ],
    "sehen": [
        ("ring", "#bfe1ff", "Lunar Mark auf dir", "Im Uhrzeigersinn raus, draußen entfernen lassen"),
        ("stern", "#e6f5ff", "Starfall ist fertig gezaubert", "Alle gegen den Uhrzeigersinn weiter"),
        ("stern", "#9fc8ff", "Blauweißer Stern am Boden", "Nicht hineinlaufen"),
        ("ring", "#a06be0", "Umbral Mark auf dir (Phase 2)", "Raus, dann sofort aus dem schwarzen Loch"),
        ("sog", "#a06be0", "Singularity in der Mitte", "Weg aus der Mitte, Defensive bereit"),
    ],
    "rollen": {
        "tank": ["m:Anara an den Rand des inneren Kreises stellen, Blick nach innen. Der Raid steht hinter ihr.",
                 "m:Lunar Fire oder Umbral Fire: Sobald der Zauber beginnt, läuft der aktive Tank raus, der andere spottet beim Treffer.",
                 "m:Ein fester Entferner für den Tank steht bereit, wenn er 20 Meter draußen ist.",
                 "l:Nicht schneller weiterziehen, als der Raid mitkommt."],
        "heil": ["m:Fünf Heiler empfohlen.",
                 "m:Marken schnell entfernen, aber erst wenn der Spieler draußen steht.",
                 "m:Vor Lunar Cascade alle voll heilen: drei Rückstöße, dann Phasenwechsel.",
                 "m:Singularity plus neue Marken ist der gefährlichste Moment: Cooldowns hierfür.",
                 "l:Nie eine Marke im Pulk entfernen."],
        "nah": ["m:Hinter Anara in einer Linie stehen.",
                "m:Mit Marke im Uhrzeigersinn raus, bevor jemand entfernt.",
                "m:Nach Starfall mitrotieren, gegen den Uhrzeigersinn.",
                "l:Nicht auf dem alten Platz stehen bleiben."],
        "fern": ["m:Hinter Anara in der Linie, nur weiter weg.",
                 "m:Mit Marke im Uhrzeigersinn raus, draußen entfernen lassen.",
                 "m:Phase 2: aus den schwarzen Löchern sofort raus.",
                 "l:Nicht durch liegende Sterne laufen."],
    },
    "klassen": {
        "paladin": "Du entfernst Marken. Warte, bis der Spieler draußen steht, dann sofort.",
        "priester": "Du entfernst Marken. Warte, bis der Spieler draußen steht, dann sofort.",
        "schurke": "Sprint für Umbral Mark aufheben: Der Sog hält dich sonst bei den anderen fest.",
        "magier": "Blinzeln bringt dich mit Marke schnell raus.",
        "krieger": "Als Tank: Mit Lunar oder Umbral Fire beim Zauberbeginn rauslaufen, der andere spottet.",
        "jaeger": "Bleib in der Linie hinter Anara, dann sind alle Wege gleich.",
        "hexer": "Gesundheitsstein für Singularity und die neuen Marken danach aufheben.",
        "schamane": "Kettenheilung nach Lunar Cascade und nach Singularity.",
        "druide": "Heilung über Zeit auf Markierte, während sie rauslaufen.",
    },
    "detail": """
<div class="toetet gold"><h4>Der Boss, an dem alle hingen</h4><p>In einer Stichprobe der ersten Nacht standen 95 Versuche gegen 3 Kills, im Schnitt 16 Versuche bis zum ersten Kill. Auch Echo wipte hier. Häufigste Todesursache in den längsten Wipes: Singularity (18), dann Starfall, Umbral Expulsion und Lunar Mark (je 9).</p></div>
<h4>Phase 1: Lunar</h4>
<ol>
<li>Anara steht am Rand des inneren Kreises, Blick nach innen. Der Raid steht in einer Linie hinter ihr.</li>
<li><b>Lunar Mark</b> auf fünf Spieler (seit dem Hotfix vom 11.12., vorher sechs): im Uhrzeigersinn raus, draußen entfernen. Wo entfernt wird, bleibt ein Collapsing Star liegen.</li>
<li><b>Starfall</b> (2,5 Sekunden Zauber, 3 Meter Umkreis, seit dem 10.12. mit Bodenanzeige) zielt auf Spielerpositionen. Ist er fertig, rotiert der Raid gegen den Uhrzeigersinn.</li>
<li>Das wiederholt sich bis <b>Lunar Cascade</b>: Raid voll heilen, näher an den Boss, keine Sterne hinter euch, dann drei Rückstöße.</li>
</ol>
<h4>Phase 2: Umbral</h4>
<ol>
<li>Kein Starfall mehr. <b>Umbral Mark</b> trifft nur drei Spieler, aber die schwarzen Löcher sind viel tödlicher als die Sterne und ziehen Nachbarn an.</li>
<li>Entferner so stellen, dass niemand abgeschnitten wird. Der Raid rückt mit jeder Marke ein Stück.</li>
<li>Nach einer Weile springt Anara in die Mitte und zaubert <b>Singularity</b>: Nicht in der Mitte stehen, wenn der Zauber endet. Danach geht es zurück in Phase 1.</li>
</ol>
<div class="toetet gold"><h4>Seit Donnerstag leichter</h4><p>Hotfix vom 10.12.: 20 % weniger Leben, Starfall mit Bodenanzeige. Hotfix vom 11.12.: Singularity und Starfall 35 % schwächer und widerstehbar, Lunar Mark nur noch fünf Ziele, seltener und 4 % schwächer, Lunar Venting 35 % schwächer, Lunar Fire mit 2 Sekunden kürzerer Abklingzeit.</p></div>
<p class="unsicher">Richtungen: Der Progress-Guide schickt die Marken im Uhrzeigersinn raus und lässt den Raid gegen den Uhrzeigersinn rotieren. Im Durchlauf-Video lief beides gegen den Uhrzeigersinn. Entscheidend ist, dass alle gleich laufen und die Sterne hinter euch liegen. Ein Guide nennt Singularity bei etwa 2:15 Minuten und rät, Anara vorher zu legen, im Progress-Guide wiederholt sich der Kampf.</p>
""",
}

BOSSE["sylvestris"] = {
    "name": "Sylvestris Dusksong", "ort": "Osten · Verdant Labyrinth", "t": 2010, "t2": 395,
    "bild": "sylvestris",
    "kurz": "Sylvestris und ihr Greif Stormwraith teilen sich das Leben. Phase 1 bis 75 %: nur Sylvestris. Phase 2 bis 50 %: nur der Greif, Sylvestris ist immun. Ab 50 % kämpfen beide gleichzeitig. Vor allem ein Heiltest.",
    "merk": [
        ("ziel", "Greif landet? Ziel wechseln.", "Bei 75 % landet Stormwraith, Sylvestris ist dann immun und greift nicht an. Alle auf den Greif. Ab 50 % sind beide aktiv, je ein Tank."),
        ("dispel", "Ruination sofort weg.", "Läuft ein einziger Fluch aus, ist der Spieler sofort tot. Entfluchen, sobald er gezaubert wird."),
        ("raus", "10 Meter Abstand, immer.", "Ricochet und der Sprung des Greifs treffen Gruppen. Aus Rain of Arrows raus, aber dabei nicht zusammenklumpen."),
    ],
    "sehen": [
        ("vogel", "#8fa3bd", "Der Greif landet (75 %)", "Ziel wechseln: alle auf den Greif"),
        ("ring", "#c9a6ff", "Fluch Ruination auf jemandem", "Sofort entfernen, sonst ist der Spieler tot"),
        ("regen", "#d9c58a", "Pfeilregen am Boden (Rain of Arrows)", "Raus, aber verteilt bleiben"),
        ("pfeil", "#ff6b5e", "Der Greif springt Spieler an", "10 Meter Abstand zueinander"),
        ("ziel", "#f0c060", "Ab 50 %: beide aktiv", "Je ein Tank, Schaden wie angesagt"),
    ],
    "rollen": {
        "tank": ["m:Sylvestris aufnehmen und vom Raid wegdrehen. Charged Shot trifft dich mit kleinem Rückstoß.",
                 "m:Zweiter Tank: Stormwraith bei 75 % aufnehmen und nach jedem Sprung an dieselbe Stelle zurückbringen.",
                 "m:Ab 50 % je ein Tank pro Boss. Der Greif hat dann eine Blitz-Aura gegen Nahkämpfer.",
                 "l:Nicht durch den Raid ziehen."],
        "heil": ["m:Verteilt stehen, rund 10 Meter Abstand.",
                 "m:Ricochet trifft bis zu 20 Spieler: Gruppenheilung. Ab 50 % steigt der Schaden deutlich.",
                 "m:Ruination ansagen, damit sofort entflucht wird.",
                 "l:Nicht zusammenklumpen, auch nicht beim Ausweichen."],
        "nah": ["m:Phase 1 Sylvestris, Phase 2 Greif, ab 50 % wie angesagt.",
                "m:Ab 50 %: Die Blitz-Aura des Greifs trifft Nahkämpfer leicht.",
                "l:Nicht auf Sylvestris bleiben, solange sie immun ist."],
        "fern": ["m:Rund 10 Meter Abstand zu allen.",
                 "m:Aus Rain of Arrows sofort raus.",
                 "m:Magier und Druiden: Ruination sofort entfluchen.",
                 "l:Nicht aufs immune Ziel schießen."],
    },
    "klassen": {
        "krieger": "Als Tank: Der zweite Tank steht für den Greif bereit.",
        "magier": "Ruination ist ein Fluch: sofort entfernen. Das ist hier deine wichtigste Aufgabe.",
        "druide": "Ruination ist ein Fluch: sofort entfernen. Das ist hier deine wichtigste Aufgabe.",
        "hexer": "Laut Durchlauf-Video treffen DoTs den Greif auch im Flug. Leg sie früh auf beide.",
        "priester": "Als Heiler: Gruppenheilung für Ricochet. Entfluchen kannst du nicht.",
        "schurke": "Ziel sofort wechseln, wenn der Greif landet.",
        "jaeger": "Halte Abstand zu den anderen, Ricochet springt.",
        "schamane": "Kettenheilung für Ricochet. Entfluchen kannst du nicht.",
        "paladin": "Entfluchen kannst du nicht. Halte den Tank am Leben.",
    },
    "detail": """
<h4>Ablauf</h4>
<ol>
<li><b>Phase 1</b> bis 75 %: Stormwraith fliegt weg. Alle auf Sylvestris, Fernkampf und Heiler verteilt mit rund 10 Metern Abstand.</li>
<li><b>Phase 2</b> von 75 bis 50 %: Stormwraith landet, Sylvestris ist immun. Der Greif springt Spieler an, danach zurück an seinen Platz.</li>
<li><b>Phase 3</b> ab 50 %: beide aktiv, der Greif mit Blitz-Aura. Der Schaden auf den Raid steigt deutlich.</li>
<li><b>Ruination</b> löst nach 10 Sekunden aus (8.669 bis 10.075 Schattenschaden laut einem Guide, laut Progress-Guide sofort tödlich). <b>Ricochet</b> trifft bis zu 20 Spieler mit je 1.874 Schaden.</li>
</ol>
<p class="unsicher">Charged Shot: Der Progress-Guide nennt den Treffer leicht, Durchlauf-Video und ein Guide nennen ihn schwer. Ein Guide teilt die Phasen nach Zeit ein (etwa 1:05 und 1:50 Minuten), der Progress-Guide nach Leben. Im Durchlauf-Video steigt Sylvestris am Ende auf den Greif, im Progress-Guide kämpfen beide getrennt mit je einem Tank. Der schriftliche Mobalytics-Guide setzt Phase 3 schon bei 60 % an.</p>
""",
}

BOSSE["minderel"] = {
    "name": "Elder Minderel", "ort": "Süden · Southern Peaks", "t": 1161, "t2": 635,
    "bild": "minderel",
    "kurz": "Teils Heilkampf, teils Adds, teils Boss. Die Heiler heilen den freundlichen Bären Ala'ro voll, während zwei Huntresses und Wellen von Adds kommen. Erst wenn Ala'ro voll ist, wird der Elder angreifbar. Ihr bestimmt, wann.",
    "merk": [
        ("adds", "Huntresses nacheinander bis 50 %.", "Zwei Huntresses, 30 Meter auseinander. Alle auf die linke bis 50 %, dann zaubert sie Lunar Rage: sofort auf die rechte wechseln."),
        ("kick", "Druid of the Claw: nie tanken.", "Er schlägt Tanks tot (30.000 bis 36.000 je Treffer), ist aber langsam. Ein Kiter mit Verlangsamung nimmt ihn, oder eine Betäubungskette, dann alle drauf."),
        ("uhr", "Phase 2 erst, wenn beide Huntresses tot sind.", "Phase 2 beginnt, sobald Ala'ro voll geheilt ist. Die Heiler entscheiden also, wann es losgeht."),
    ],
    "sehen": [
        ("flaeche", "#dfe8ff", "Lichtstrahl unter dir (Lucent Beam)", "Rausgehen"),
        ("wirbel", "#c9a6ff", "Huntress kanalisiert Lunar Rage", "Weg von ihr, alle auf die andere"),
        ("add", "#b08a5a", "Druid of the Claw (Bär) taucht auf", "Kiter nimmt ihn, oder Betäubungskette"),
        ("kegel", "#ff6b5e", "Der Elder dreht sich zu dir (Cyclone)", "Aus seiner Blickrichtung raus"),
        ("ring", "#a06be0", "Prismatic Affliction auf jemandem", "Sofort entfluchen"),
    ],
    "rollen": {
        "tank": ["m:Die Huntresses an die beiden Seiten des Elders ziehen, 30 Meter auseinander.",
                 "m:Aus Lunar Rage rausgehen, wenn es geht.",
                 "m:Phase 2: Der zweite Tank nimmt laufend neue Adds auf. Bei Faerie Fire auf dem Tank den Boss abspotten.",
                 "m:Nach jedem Cyclone den Boss wegziehen, damit er auf dem Rückweg niemanden trifft.",
                 "l:Druid of the Claw nie tanken."],
        "heil": ["m:Phase 1: Ala'ro voll heilen, aber erst, wenn beide Huntresses tot sind.",
                 "m:Phase 2: Moonfire auf alle durchheilen.",
                 "m:Prismatic Affliction sofort entfluchen (Magier, Druiden).",
                 "l:Ala'ro nicht zu früh auf 100 % bringen."],
        "nah": ["m:Erst die linke Huntress auf 50 %, dann sofort auf die rechte.",
                "m:Sentinels, die zum Raid kommen, sofort umhauen.",
                "m:Phase 2: Cyclone kommt in Blickrichtung des Bosses: zur Seite.",
                "l:Nie in Lunar Rage stehen, der Schaden ist enorm."],
        "fern": ["m:Druids of the Talon sofort töten: Sie schaden Ala'ro.",
                 "m:Gegner auf den Eisplattformen links und rechts töten (Durchlauf-Video).",
                 "m:Druid of the Claw: Kiter mit Verlangsamung, sobald er genug Bedrohung hat, alle drauf.",
                 "l:Nicht in Lucent Beam stehen bleiben."],
    },
    "klassen": {
        "krieger": "Concussion Blow gehört in die Betäubungskette für den Druid of the Claw.",
        "paladin": "Hammer of Justice gehört in die Betäubungskette für den Druid of the Claw.",
        "schurke": "Kidney Shot und Cheap Shot gehören in die Betäubungskette für den Druid of the Claw.",
        "jaeger": "Concussive Shot verlangsamt: Du eignest dich als Kiter für den Druid of the Claw.",
        "magier": "Prismatic Affliction entfluchen. Frostzauber verlangsamen den Druid of the Claw.",
        "druide": "Prismatic Affliction entfluchen. Als Heiler: Ala'ro erst voll heilen, wenn angesagt.",
        "priester": "Ala'ro erst voll heilen, wenn angesagt. Phase 2: Moonfire auf alle.",
        "schamane": "Kettenheilung gegen Moonfire in Phase 2.",
        "hexer": "Flächenschaden auf die Sentinels, die zum Raid kommen.",
    },
    "detail": """
<h4>Phase 1</h4>
<ol>
<li>Der Elder ist immun und passiv. Ala'ro, ein freundlicher Bär, liegt verletzt da.</li>
<li>Links und rechts erscheint je eine Huntress (rund 314.000 Leben). 30 Meter auseinander tanken.</li>
<li>Linke Huntress auf 50 %: Sie kanalisiert Lunar Rage. Sofort auf die rechte wechseln.</li>
<li>Laufend kommen Adds: Sentinels, Druids of the Talon (schaden Ala'ro), Druid of the Claw.</li>
<li>Sind beide Huntresses tot, heilen die Heiler Ala'ro auf 100 %.</li>
</ol>
<h4>Phase 2</h4>
<ol>
<li>Der Elder kämpft (rund 1,6 Millionen Leben, seit dem Hotfix vom 10.12. 10 % weniger). Ala'ro betäubt Boss und Adds immer wieder für 10 Sekunden.</li>
<li>Die Druids of the Talon laufen jetzt zum Raid und schlagen zu.</li>
<li>Cyclone in Blickrichtung des Bosses, Faerie Fire auf dem Tank, Moonfire auf alle, Prismatic Affliction zum Entfluchen.</li>
<li>Kills dauern laut einem Guide etwa 5 Minuten.</li>
</ol>
<p class="unsicher">Die Zahlen zu Huntresses, Elder und Bären-Treffern stammen aus einem Guide. Den Strahl nennt der Progress-Guide Lucent Beam, das Durchlauf-Video Lunar Beam.</p>
""",
}

BOSSE["stillwind"] = {
    "name": "Tracker Stillwind", "ort": "Süden · Southern Peaks", "t": 1439, "t2": 774,
    "bild": "stillwind",
    "kurz": "Ein Kampf um saubere Bewegung. Der Raid steht eng um den Boss, weicht gemeinsam aus und hält sich gegen den Wind in der Mitte. Wer von der Plattform gedrückt wird, ist sofort tot.",
    "merk": [
        ("sammeln", "Eng um den Boss, nie beim Tank.", "Der ganze Raid steht dicht um den Boss, nur nicht auf der Seite des Tanks. So ist Multi-Shot ein Schritt zur Seite."),
        ("boden", "Freezing Arrow: alle zusammen weg.", "Die Fallen werden nach 3 Sekunden scharf und betäuben. Der Raid zieht gemeinsam weiter, der Tank zuerst. Die Fallen bleiben liegen."),
        ("wind", "Howling Wind: dagegen laufen.", "Der Wind drückt Richtung Rand. Dagegen anlaufen reicht. Wer von der Plattform fällt, ist tot, auch am Eingang."),
    ],
    "sehen": [
        ("kegel", "#ff6b5e", "Multi-Shot zielt auf deine Seite", "Einen Schritt zur Seite"),
        ("flaeche", "#bfe8ff", "Frostfalle am Boden", "Nicht betreten, sie betäubt"),
        ("pfeil", "#9fd4ff", "Der Wind schiebt (Howling Wind)", "Gegen den Wind laufen"),
        ("ring", "#ff6b5e", "Serrated Barb, Blutung", "Heiler: sofort heilen"),
        ("flaeche", "#ff8a3c", "Feuerklinge aktiv (Buff am Boss)", "Weg vom Tank: Burning Blade trifft um ihn herum"),
    ],
    "rollen": {
        "tank": ["m:Er wechselt zwischen Feuer- und Frostklinge, sein Buff zeigt, welche gerade aktiv ist.",
                 "m:Feuer: Burning Blade trifft auch um dich herum. Stell dich so, dass niemand neben dir steht, auch nach Multi-Shot.",
                 "m:Frost: bei Pierce Armor wechseln. Chilling Blade stapelt.",
                 "m:Bei Freezing Arrow gehst du zuerst, der Raid folgt.",
                 "l:Nie zum Raid drehen."],
        "heil": ["m:Hoher Schaden auf Tank und Raid. Der Progress-Guide rät, einen DPS als Heiler umzuskillen.",
                 "m:Serrated Barb ist die häufigste Todesursache: sofort heilen.",
                 "m:Eng beim Raid bleiben, dann reicht ein Schritt aus Multi-Shot.",
                 "l:Nicht am Rand stehen."],
        "nah": ["m:Eng um den Boss, nicht auf der Tankseite.",
                "m:Multi-Shot: sofort einen Schritt zur Seite.",
                "m:Freezing Arrow: mit dem Raid weiterziehen.",
                "l:Nach Multi-Shot nicht zum Tank aufrücken."],
        "fern": ["m:Mit am Boss stehen, nicht weit weg: Sonst schaffst du es nicht aus dem Kegel.",
                 "m:Den Raid ungefähr in der Mitte der Arena halten.",
                 "m:Howling Wind: gegen den Wind laufen.",
                 "l:Nicht in Frostfallen laufen."],
    },
    "klassen": {
        "krieger": "Als Tank: Feuer- oder Frostklinge am Buff des Bosses ablesen.",
        "jaeger": "Hier droppt laut Progress-Guide das Buch für Tranquilizing Shot. Ein Jäger braucht es beim Council.",
        "schurke": "Sprint hilft gegen den Wind.",
        "magier": "Steh nah am Boss, nicht am Rand.",
        "hexer": "Steh nah am Boss, nicht am Rand.",
        "druide": "Heilung über Zeit gegen die Blutungen.",
        "paladin": "Als Heiler: Der Tank nimmt hier sehr viel Schaden.",
        "priester": "Gruppenheilung gegen die Blutungen.",
        "schamane": "Kettenheilung gegen die Blutungen.",
    },
    "detail": """
<h4>Ablauf</h4>
<ol>
<li>Der ganze Raid steht dicht um den Boss, ungefähr in der Mitte der Arena, nie auf der Seite des Tanks.</li>
<li><b>Multi-Shot</b>: Kegel auf einen zufälligen Spieler. Weil alle nah stehen, reicht ein Schritt zur Seite.</li>
<li><b>Freezing Arrow</b>: Fallen erscheinen, sind nach 3 Sekunden scharf und betäuben. Sie bleiben den ganzen Kampf liegen.</li>
<li><b>Howling Wind</b>: erst leichter, dann starker Schub zum Rand. Gegen den Wind laufen. Tipp aus dem Progress-Guide: Eine Frostfalle absichtlich auslösen mildert den starken Schub.</li>
<li><b>Serrated Barb</b>: 2.226 bis 2.460 Schaden plus Blutung auf zufälligen Spielern.</li>
</ol>
<p class="unsicher">Rund 2,3 Millionen Leben. Laut einem Guide wird er ab etwa 3:00 bis 3:22 Minuten wütend, Kills dauern 3:40 bis 3:55. Auf dem Weg: Schneeriesen einzeln ziehen, sie machen sehr viel Schaden (inzwischen abgeschwächt).</p>
""",
}

BOSSE["bandalar"] = {
    "name": "Bandalar", "ort": "Pflichtboss · The Rootspire", "t": 81, "t2": 83,
    "bild": "bandalar",
    "kurz": "Einfacher Einstieg mit festem Takt: Treants, Wurzeln, Blitz. Seit dem Hotfix vom 10.12. hat er 20 % weniger Leben (vorher rund 1,9 Millionen).",
    "merk": [
        ("raus", "Blitz auf dir? RAUS.", "Heaven's Wrath markiert drei Spieler. Nach etwa 6 Sekunden knallt es im Umkreis von 10 Metern. Lauf raus, nicht auf die anderen Markierten zu."),
        ("adds", "Die Bäume kommen zum Boss.", "Der zweite Tank holt jede Treant-Welle unter den Boss, aber nicht vor ihn. Dort hauen alle sie mit Flächenschaden weg."),
        ("dispel", "Wurzeln sofort entfernen.", "Fünf Spieler werden festgewurzelt, direkt danach kommt Heaven's Wrath. Priester und Paladine entfernen sofort."),
    ],
    "sehen": [
        ("ring", "#9fd0ff", "Debuff Heaven's Wrath auf dir", "Sofort raus, 10 Meter weg von allen"),
        ("add", "#b08a5a", "Treants laufen herein", "Stehen bleiben. Sie kommen zum Boss"),
        ("wurzel", "#63d68b", "Du bist festgewurzelt", "Ruhig bleiben, die Heiler entfernen es"),
        ("kegel", "#ff6b5e", "Du stehst vor dem Boss", "Zur Seite. Vorn steht nur der Tank"),
    ],
    "rollen": {
        "tank": ["m:Haupttank: als Erster hinein, Boss an den Rand der Plattform, Gesicht nach außen.",
                 "m:Wild Slash trifft alle 20 Sekunden einen Kegel von 15 Metern vor ihm. Dort stehst nur du.",
                 "m:Zweiter Tank: jede Treant-Welle einsammeln (erste nach rund 20 Sekunden, dann jede Minute) und unter den Boss ziehen, nicht davor.",
                 "l:Den Boss nicht mehr drehen, wenn er einmal steht."],
        "heil": ["m:Vier bis fünf Heiler, hinter dem Boss beim Nahkampf.",
                 "m:Wurzeln sofort entfernen (Magie: Priester und Paladine), denn gleich danach müssen drei Spieler rauslaufen.",
                 "m:Der Haupttank bekommt viel Schaden, bei langen Kills wird das Mana knapp.",
                 "l:Nicht im Kegel vor dem Boss stehen."],
        "nah": ["m:Hinter dem Boss stehen, zusammen mit den Heilern.",
                "m:Treants mit Flächenschaden mitnehmen, sobald sie unter dem Boss stehen.",
                "m:Mit Heaven's Wrath sofort raus aus dem Pulk.",
                "l:Nicht den Treants entgegenlaufen."],
        "fern": ["m:Etwas weiter draußen stehen als Nahkampf und Heiler.",
                 "m:Erst die Treants mit Flächenschaden, dann der Boss.",
                 "m:Mit Heaven's Wrath nach außen laufen, weg von den anderen Markierten.",
                 "l:Nie vor den Boss stellen."],
    },
    "klassen": {
        "krieger": "Als Schutz-Krieger den Boss nach außen drehen. Als Fury: Cleave und Whirlwind, sobald die Treants am Boss stehen.",
        "paladin": "Cleanse entfernt die Wurzeln. Als Schutz-Paladin sammelst du die Treants ein.",
        "jaeger": "Multi-Shot auf die Treants am Boss.",
        "schurke": "Blade Flurry auf die Treants am Boss. Sprint für Heaven's Wrath aufheben. Schläge auf den Boss kosten wegen der Thorns Aura Leben: Verband bereithalten.",
        "priester": "Dispel Magic entfernt die Wurzeln. Markierte zuerst.",
        "schamane": "Naturwiderstands-Totem: Fast aller Schaden hier ist Natur. Kettenblitz auf die Treants.",
        "magier": "Flächenschaden auf die Treants, sobald sie beim Tank stehen.",
        "hexer": "Flächenschaden auf die Treants am Boss. Gesundheitssteine vorher verteilen.",
        "druide": "Die Wurzeln sind Magie, die entfernen Priester und Paladine. Du hältst den Haupttank durch Wild Slash am Leben.",
    },
    "detail": """
<h4>Ablauf im Takt</h4>
<ol>
<li>Der Haupttank läuft zuerst hinein, zieht den Boss an den Rand der runden Plattform und dreht ihn nach außen.</li>
<li><b>Force of Nature</b> nach rund 20 Sekunden, dann jede Minute: sechs bis sieben Treants laufen von außen herein.</li>
<li><b>Entangling Roots</b> auf fünf Spieler, direkt danach <b>Heaven's Wrath</b> auf drei Spieler.</li>
<li>Bei rund 10 % nur noch den Boss angreifen. Stirbt er, verschwinden alle Treants.</li>
</ol>
<p class="unsicher">Thorns Aura: Schläge auf den Boss lösen Naturschaden aus, in den Logs 38 bis 44 % des Schadens am Raid. Manche Raids lassen Nahkämpfer deshalb nur die Treants schlagen.</p>
""",
}

BOSSE["gloomlurker"] = {
    "name": "Old Gloomlurker", "ort": "Norden · The Undergrove", "t": 187, "t2": 891,
    "bild": "gloomlurker",
    "kurz": "Ein Kampf im Nebel: Die Sicht reicht nur 24 Meter. Zwei Tanks, ein Add für den zweiten Tank und alle 44 Sekunden ein Horror irgendwo im Raum, das dem ganzen Raid schadet, bis es stirbt.",
    "merk": [
        ("ping", "Horror da? Finden, pingen, töten.", "Beim Zauber Beseech the Mists verteilen sich alle rundum um den Boss. Wer das Horror findet, pingt. Es bewegt sich nicht und schadet allen, bis es stirbt."),
        ("kick", "Fog Lurker nie angreifen.", "Der zweite Tank sucht den Fog Lurker sofort und bringt ihn zum Boss. Sonst rührt ihn niemand an."),
        ("mitte", "Boss nie in 30 Meter Nähe des Horrors.", "So steht es im Progress-Guide. Beide Tanks stehen ganz oben auf der Bedrohungsliste, damit der Boss nach Mournful Blow nicht wegläuft."),
    ],
    "sehen": [
        ("nebel", "#b9b5a4", "Heller Nebel, du siehst kaum etwas", "Bei der Gruppe bleiben, auf Pings achten"),
        ("ping", "#ffe36b", "Ping oder Marker im Nebel", "Hinlaufen und das Horror töten"),
        ("pfeil", "#5aa7ff", "Der Tank fliegt weg (Mournful Blow)", "Zweiter Tank übernimmt sofort"),
        ("welle", "#ff6b5e", "Gruesome Wail, etwa alle 18 Sekunden", "Fernkämpfer: mehr als 30 Meter Abstand zum Boss"),
    ],
    "rollen": {
        "tank": ["m:Schnell sein: Boss und Fog Lurker laufen beide getarnt Streife.",
                 "m:Zweiter Tank: den Fog Lurker sofort suchen und zum Boss bringen.",
                 "m:Beide Tanks auf Platz eins und zwei der Bedrohung: Mournful Blow löscht die Bedrohung des Ziels (laut Mobalytics derzeit fehlerhaft).",
                 "l:Den Boss nie in 30 Meter Nähe des Horrors bringen."],
        "heil": ["m:Fünf Heiler empfohlen.",
                 "m:Solange ein Horror lebt, bekommt jeder laufend Schaden: Gruppenheilung.",
                 "m:Bei der Gruppe bleiben. Wer weiter als 24 Meter weg ist, den sieht niemand.",
                 "l:Nicht allein im Nebel zurückbleiben."],
        "nah": ["m:Beim Ping zum Horror rennen, töten, zurück zum Boss.",
                "m:Ohne Horror eng beim Boss stehen.",
                "l:Den Fog Lurker nicht anfassen."],
        "fern": ["m:Mehr als 30 Meter vom Boss stehen, dann trifft Gruesome Wail nicht (vor dem Hotfix 1.874 Schaden, seit 10.12. 10 % weniger).",
                 "m:Beim Zauber Beseech the Mists rundum ausschwärmen und suchen.",
                 "l:Das Horror nicht zum Boss ziehen."],
    },
    "klassen": {
        "krieger": "Als Tank: Nach Mournful Blow ist deine Bedrohung weg. Der andere übernimmt, du baust neu auf.",
        "paladin": "Als Heiler: Im Nebel siehst du nur, wer nah bei dir steht.",
        "jaeger": "Hunter's Mark auf das Horror, dann sieht es im Nebel jeder.",
        "schurke": "Sprint zum Horror. Die großen Cooldowns gehören auf den Boss.",
        "priester": "Als Heiler: Im Nebel siehst du nur, wer nah bei dir steht.",
        "schamane": "Kettenheilung, solange ein Horror lebt.",
        "magier": "Du stehst ohnehin weit weg vom Boss und erreichst das Horror meist schnell.",
        "hexer": "Deine DoTs auf dem Boss laufen weiter, während du aufs Horror wechselst.",
        "druide": "Als Heiler: Im Nebel siehst du nur, wer nah bei dir steht.",
    },
    "detail": """
<h4>Ablauf</h4>
<ol>
<li>Der Boss und der Fog Lurker laufen getarnt Streife. Die Tanks nehmen beide sofort auf, damit kein anderer Spieler im Nebel verloren geht.</li>
<li>Nach 30 Sekunden zum ersten Mal, dann etwa alle 44 Sekunden: <b>Beseech the Mists</b> ruft ein Mist-Forgotten Horror (rund 75.000 Leben, seit dem Hotfix vom 10.12. 25 % weniger), das stehen bleibt und Schaden auf alle kanalisiert.</li>
<li>Steht das Horror noch, wenn das nächste kommt, sind es zwei.</li>
<li><b>Mournful Blow</b> stößt den Tank weg und löscht seine Bedrohung.</li>
</ol>
<p class="unsicher">Die Sichtweite nennt der Progress-Guide mit 24 Metern, ein Guide mit unter 30. Eine Quelle warnt: Wer im Kampf das Wasser verlässt, setzt den Boss zurück. Die Gilde im Durchlauf-Video spielte mit zwei festen Gruppen, der Progress-Guide lässt alle rundum suchen.</p>
""",
}

BOSSE["decay"] = {
    "name": "Ancient of Decay", "ort": "Osten · Verdant Labyrinth", "t": 1606, "t2": 143,
    "bild": "decay",
    "kurz": "Ein Kampf um Platz und um diszipliniertes Entfernen. Jede entfernte Krankheit legt ein Pilzfeld, und wer hineinläuft, steckt sich an. Seit dem Hotfix vom 10.12. hat er 20 % weniger Leben (vorher rund 2 Millionen).",
    "merk": [
        ("rand", "Mycosis? Links raus.", "Drei Spieler bekommen die Krankheit (Pilz-Symbol). Sie laufen gegen den Uhrzeigersinn, also nach links, aus dem Raid und werden draußen entfernt."),
        ("kick", "Nie zufällig entfernen.", "Ein einziger fester Entferner. Wird mitten im Raid entfernt, liegt das Pilzfeld im Raid, und die Kette läuft."),
        ("sammeln", "Putrefaction: alle im Uhrzeigersinn.", "Der Raid zieht als Einheit im Uhrzeigersinn weiter, weg von den Feldern. Die Pilze brauchen eine Weile: Ein paar Schritte pro Sekunde reichen."),
    ],
    "sehen": [
        ("ring", "#7dff8a", "Debuff Mycosis (Pilz-Symbol) auf dir", "Links raus, draußen entfernen lassen"),
        ("pilz", "#8f3a36", "Rotbraunes Pilzfeld am Boden", "Nie betreten, auch nicht auf dem Rückweg"),
        ("pfeil", "#f0c060", "Putrefaction: der Raid zieht um", "Gemeinsam im Uhrzeigersinn"),
        ("kegel", "#ff6b5e", "Du stehst vor dem Boss", "Zur Seite. Der Atem reicht 15 Meter"),
    ],
    "rollen": {
        "tank": ["m:Den Boss vom Raid weggedreht halten, der Raid steht in einer Linie hinter ihm.",
                 "m:Rotting Breath: Wechsel bei zwei Stapeln.",
                 "m:Auch du kannst Mycosis bekommen: dann ebenfalls nach links raus.",
                 "l:Den Boss nie zum Raid drehen."],
        "heil": ["m:Ein fester Entferner, sonst niemand. Krankheiten entfernen Priester, Schamanen und Paladine, Druiden nicht.",
                 "m:Erst entfernen, wenn der Spieler draußen links steht.",
                 "m:Nach Rotting Breath bekommt der Tank 25 % weniger Heilung.",
                 "l:Nie im Raid entfernen."],
        "nah": ["m:Mit Mycosis sofort links raus.",
                "m:Auf dem Rückweg um die Felder herum laufen.",
                "l:Nie am Boss entfernen lassen."],
        "fern": ["m:In der Linie hinter dem Boss stehen.",
                 "m:Mit Mycosis links raus, Felder gehören auf diese Seite.",
                 "l:Nicht quer durch den Raum laufen."],
    },
    "klassen": {
        "krieger": "Als Tank: Wechsel bei zwei Stapeln Rotting Breath.",
        "paladin": "Du entfernst Krankheiten. Nur wenn du als fester Entferner eingeteilt bist.",
        "jaeger": "Naturwiderstand hilft: Mycosis und Sporen sind Natur.",
        "schurke": "Mit Mycosis Sprint nach links raus. Ein Großer Naturschutztrank kauft dir Zeit.",
        "priester": "Du entfernst Krankheiten. Nur wenn du als fester Entferner eingeteilt bist.",
        "schamane": "Du entfernst Krankheiten, wenn eingeteilt. Naturwiderstands-Totem stellen.",
        "magier": "Mit Mycosis Blinzeln nach links raus.",
        "hexer": "In der Linie hinter dem Boss bleiben, dann ist der Weg nach links kurz.",
        "druide": "Krankheiten kannst du nicht entfernen.",
    },
    "detail": """
<h4>Ablauf</h4>
<ol>
<li>Der Raid steht in einer Linie hinter dem Boss, der Boss schaut weg.</li>
<li><b>Mycosis</b> trifft drei Spieler gleichzeitig: vor dem Hotfix 515 Naturschaden pro Sekunde und ohne Entfernen nach etwa 15 Sekunden tödlich, seit 10.12. 20 % schwächer. Links raus, draußen entfernen.</li>
<li>Wer über ein Pilzfeld läuft, bekommt Mycosis auch.</li>
<li><b>Putrefaction</b>: Pilze entstehen schnell, explodieren aber erst nach einer Weile. Der Raid zieht gemeinsam im Uhrzeigersinn weiter, links ist dann frei für die nächsten Felder.</li>
<li>Gut gemacht steigt der Debuff Spore-Scarred nie hoch.</li>
</ol>
<p class="unsicher">Trash vorher: Den Steelbark Ancient mit Feuerschaden angreifen, das senkt seinen Schild. Ein Forenbericht nennt 2,5 Stunden Wipes an diesem Boss, meist weil das Entfernen durcheinanderlief.</p>
""",
}

BOSSE["council"] = {
    "name": "Council of Thorns", "ort": "Schluss · The Rootspire", "t": 2135, "t2": 1222,
    "bild": "council",
    "kurz": "Vier Druiden mit gemeinsamem Leben, jeder mit eigener Aura von 20 Metern und eigenem Tank. Laut Progress-Guide der mit Abstand komplizierteste Kampf. Jede Tranquility kicken, Treants im Griff behalten, aus Hurricane raus.",
    "merk": [
        ("kick", "Jede Tranquility kicken.", "Mave Whisperwind zaubert Tranquility in 1,5 Sekunden. Jedes Mal unterbrechen, mit Ersatz-Unterbrechern."),
        ("adds", "Sendariel und seine Treants zuerst.", "Elder Sendariel ruft oft je sechs Treants. Flächenschaden erst, wenn der Tank sie hat. Große Cooldowns, wenn sich ein paar gesammelt haben."),
        ("raus", "Hurricane? Sofort raus.", "Trifft einen zufälligen Spieler, hält 30 Sekunden und macht viel Schaden. Alle raus, auch die Tanks."),
    ],
    "sehen": [
        ("cast", "#63d68b", "Mave zaubert Tranquility", "Sofort kicken"),
        ("wirbel", "#5fd39a", "Grüner Wirbel über dem Sendariel-Tank", "Treants kommen: Flächenschaden erst nach dem Tank"),
        ("wirbel", "#9db3a8", "Hurricane", "Sofort raus, gilt für alle"),
        ("ring", "#b9d86a", "Insect Swarm auf dir", "Gift entfernen lassen"),
        ("flaeche", "#a06be0", "Arkan-Fläche unter dem Starsong-Tank", "Tank geht raus, Moonfire sofort entfernen"),
    ],
    "rollen": {
        "tank": ["m:Vier Tanks, je einer pro Boss, weit verteilt.",
                 "m:Baelin Ashleaf hinter die Säule ziehen: Sein Empowering Roar wirkt nur mit Sichtlinie. In Sicht der Heiler bleiben.",
                 "m:Sendariel am besten ein Schutz-Paladin: Consecration hat keine Zielgrenze und bindet neue Treants.",
                 "m:Lady Starsong: Nach Moonfire aus der Arkan-Fläche gehen. Ein robuster Hexer kann sie außerhalb ihrer Aura tanken.",
                 "m:Baelin: Cooldowns für die Dire-Bear-Form.",
                 "l:Aus Hurricane auch dann raus, wenn deine Position kurz leidet."],
        "heil": ["m:Locker in der Mitte zwischen den Bossen, zuständig zuerst für deinen Tank.",
                 "m:Moonfire auf dem Starsong-Tank sofort entfernen (Magie).",
                 "m:Mass Insect Swarm trifft 10 Spieler: Gift sofort entfernen.",
                 "l:Nicht in Hurricane stehen bleiben."],
        "nah": ["m:Sendariel und seine Treants sind euer Ziel.",
                "m:Barkskin auf Sendariel: nur noch Treants angreifen, bis es weg ist.",
                "m:Ein Krieger oder Schurke kann Extra-Unterbrecher bei Mave sein.",
                "l:Nicht in die Auren der anderen Bosse laufen."],
        "fern": ["m:Locker in der Mitte, so dass du mehrere Bosse für DoTs erreichst.",
                 "m:Hauptziel Sendariel. Bei Barkskin kurz auf einen anderen Boss.",
                 "m:Jäger mit Tranquilizing Shot: Tiger's Lust bei Baelin sofort entfernen.",
                 "l:Flächenschaden nicht vor dem Tank auf neue Treants."],
    },
    "klassen": {
        "paladin": "Als Schutz-Paladin tankst du Sendariel und die Treants: Consecration hat keine Zielgrenze.",
        "krieger": "Als Schutz-Krieger: Mave Whisperwind tanken und jede Tranquility kicken.",
        "jaeger": "Mit Tranquilizing Shot (Buch von Tracker Stillwind): Sichtlinie zu Baelin halten und Tiger's Lust sofort entfernen.",
        "magier": "Counterspell als Ersatz bei Mave.",
        "schamane": "Earth Shock als Ersatz bei Mave. Poison Cleansing Totem gegen Insect Swarm.",
        "hexer": "Ein robuster Hexer kann Lady Starsong außerhalb ihrer Aura tanken.",
        "priester": "Moonfire auf dem Starsong-Tank sofort entfernen.",
        "druide": "Abolish Poison gegen Mass Insect Swarm.",
        "schurke": "Kick: Du kannst als Extra-Unterbrecher bei Mave stehen.",
    },
    "detail": """
<h4>Die vier Druiden</h4>
<ol>
<li><b>Mave Whisperwind</b>: Tranquility (1,5 Sekunden), sonst nur leichte Treffer auf ihren Tank.</li>
<li><b>Baelin Ashleaf</b>: Katze mit Blutungen und Tiger's Lust, dann Bär mit Maul. Empowering Roar gibt allen Bossen stapelnd 10 % mehr Schaden, nur mit Sichtlinie. Am Ende der Bärenform 10 Sekunden betäubt mit 25 % mehr Schaden.</li>
<li><b>Lady Starsong</b>: Moonfire auf ihren Tank, danach eine Arkan-Fläche. Mass Insect Swarm auf 10 Spieler.</li>
<li><b>Elder Sendariel</b>: Force of Nature mit je sechs Treants, Hurricane auf zufällige Spieler, Barkskin.</li>
</ol>
<h4>Zwei Strategien</h4>
<ol>
<li><b>Allgemein (Progress-Guide):</b> Bosse verteilen, Baelin hinter die Säule, Heiler und Fernkampf locker in der Mitte. Landet Hurricane auf Sendariel, rotiert der Raid.</li>
<li><b>Race-Strategie (Durchlauf-Video):</b> Sendariel bleibt unten, die anderen drei werden die Rampe hoch gezogen. Unten kiten Jäger, Magier und ein Paladin die Treants endlos. Braucht eine passende Gruppe und viel Absprache.</li>
</ol>
<p class="unsicher">Wer Hurricane und die Treants wirkt: Beide Videos und der schriftliche Mobalytics-Guide nennen Elder Sendariel, nur ein älterer Guide nennt Baelin Ashleaf. Dass Empowering Roar nur mit Sichtlinie wirkt, hält der Progress-Guide selbst für möglicherweise unbeabsichtigt. Gemeinsames Leben laut einem Guide rund 2,5 Millionen, erster Kill nach sieben Wipes.</p>
""",
}

BOSSE["nythus"] = {
    "name": "Nythus the Dreambound", "ort": "Schluss · The Rootspire", "t": 2462, "t2": 1543,
    "bild": "nythus",
    "kurz": "Ein Baumriese, der sich auflädt. Ihr tötet die Ranken, bevor sie Spieler zerquetschen, und verteilt euch gegen den Kettenblitz. Bei vollem Mana kommt eure starke Phase: 30 Sekunden Turbo, dann 10 Sekunden Boss betäubt mit doppeltem Schaden.",
    "merk": [
        ("ziel", "Ranken zuerst.", "Crushing Brambles fesseln Spieler und töten sie, wenn der Zauber durchläuft. Wer gefesselt ist, haut auf die eigene Ranke. Notfalls betäuben: Das stoppt den Zauber."),
        ("raus", "Verteilt gegen Emerald Lightning.", "Der Kettenblitz springt von Spieler zu Spieler und wird mit jedem Sprung stärker. Fernkampf verteilt, Nahkampf und Heiler gesammelt auf einer Seite."),
        ("uhr", "Bei vollem Mana: Cooldowns aufheben.", "Bei 100 % Mana stößt er alle zurück. 30 Sekunden lang 1.000 % mehr Manaregeneration und 15 % Tempo, dann ist er 10 Sekunden betäubt und nimmt 100 % mehr Schaden."),
    ],
    "sehen": [
        ("wurzel", "#63d68b", "Du bist in Ranken gefesselt", "Deine eigene Ranke angreifen"),
        ("cast", "#63d68b", "Ranken-Zauber läuft fast durch", "Betäuben: Das stoppt ihn"),
        ("blitz", "#7dff8a", "Kettenblitz springt", "Abstand halten, nicht zwischen Gruppen laufen"),
        ("kegel", "#ff6b5e", "Breath of Decay vorn", "Nur der Tank vorn, Wechsel bei zwei Stapeln"),
        ("sog", "#5fd39a", "Rückstoß bei vollem Mana", "30 Sekunden Turbo, dann alles auf den betäubten Boss"),
    ],
    "rollen": {
        "tank": ["m:Boss zu einer Seite der Arena drehen.",
                 "m:Wechsel bei zwei Stapeln Breath of Decay.",
                 "m:Auch der Tank kann in Ranken landen: Dann hilft der Fernkampf.",
                 "l:Den Boss nicht zur Gruppe drehen."],
        "heil": ["m:Gesammelt mit dem Nahkampf auf der anderen Seite.",
                 "m:Rootbound Agony trifft alle laufend: Naturwiderstand hilft.",
                 "m:In der Turbo-Phase alle teuren Heilungen, das Mana kommt sofort zurück.",
                 "l:Nicht zu nah an den verteilten Fernkämpfern stehen."],
        "nah": ["m:Gesammelt auf der Seite gegenüber dem Tank.",
                "m:Gefesselt: eigene Ranke angreifen.",
                "m:Während der Betäubung des Bosses alle Cooldowns.",
                "l:Nicht zwischen den Fernkampfgruppen durchlaufen."],
        "fern": ["m:Verteilt im Raum, rund 15 Meter Abstand, höchstens zu zweit oder dritt.",
                 "m:Ranken bei anderen sofort angreifen, auch beim Tank.",
                 "m:Kurz vor der Betäubung kommen Ranken: Ihr könnt sie für den Schadensbonus kurz ignorieren.",
                 "l:Nicht zusammenrücken."],
    },
    "klassen": {
        "schamane": "Naturwiderstands-Totem: Der meiste Schaden ist Natur.",
        "jaeger": "Aspect of the Wild, falls Schamanen fehlen. Ranken bei anderen sofort angreifen.",
        "paladin": "Hammer of Justice stoppt eine Ranke, die gleich durchzaubert.",
        "schurke": "Kidney Shot stoppt eine Ranke, die gleich durchzaubert.",
        "krieger": "Als Tank: Wechsel bei zwei Stapeln Breath of Decay.",
        "priester": "In der Turbo-Phase alle teuren Heilungen, das Mana kommt sofort zurück.",
        "druide": "In der Turbo-Phase alle teuren Heilungen, das Mana kommt sofort zurück.",
        "magier": "Ranken bei anderen sofort angreifen, verteilt bleiben.",
        "hexer": "Ranken bei anderen sofort angreifen, verteilt bleiben.",
    },
    "detail": """
<h4>Ablauf</h4>
<ol>
<li>Der Kampf startet, sobald jemand Nythus anspricht.</li>
<li>Tank dreht ihn zu einer Seite, Nahkampf und Heiler stehen gesammelt auf der anderen, Fernkampf verteilt.</li>
<li><b>Crushing Brambles</b>: Ranken fesseln Spieler. Laut einem Guide fünf Spieler, je Ranke rund 25.000 Leben.</li>
<li>Bei 100 % Mana: Rückstoß, 30 Sekunden Turbo für den Raid, dann 10 Sekunden Betäubung mit 100 % mehr Schaden. Direkt davor kommen Ranken.</li>
</ol>
<div class="toetet gold"><h4>Stand 12.12.2026: verbuggt</h4><p>Laut Progress-Guide lädt Nythus nach einer Phase kein Mana mehr. Viele Gilden stellen deshalb alle in den Nahkampf außer drei, vier Fernkämpfern, die den Blitz abfangen. Springt der Blitz dann doch in den Nahkampf: sofort verteilen.</p></div>
<p class="unsicher">Laut einem Guide endet der Kampf bei 10 %, rund 3,3 Millionen Leben, sechs oder mehr Heiler empfohlen. Die Gilde im Durchlauf-Video spielte ebenfalls sechs Heiler.</p>
""",
}

BOSSE["wildking"] = {
    "name": "The Wild King", "ort": "Schluss · The Rootspire · Endboss", "t": 2713, "t2": 1682,
    "bild": "wildking",
    "kurz": "Der Endboss und der schwerste Kampf. Drei Tierformen im Wechsel, ab rund 65 % jagen Wild Spirits die Spieler, ab 45 % die Wildform mit allem zusammen. Vor allem ein Spirit-Check.",
    "merk": [
        ("raus", "Spirit an dir? Weg, bis er tot ist.", "Alle 8 Sekunden erscheint am Rand ein Wild Spirit und verfolgt einen Spieler. Kommt er auf 10 Meter heran, explodiert er und tötet alles. Blauer Strahl auf dich: Du bist gemeint."),
        ("ziel", "Spirits durch den Boss ziehen.", "Dort trifft sie der Nahkampf-Cleave. Fernkampf legt sofort DoTs auf jeden Spirit. Nie gierig sein."),
        ("kick", "Kettenblitz nur auf den Tank.", "In der Echsenform springt Chain Lightning. Er darf nur den Tank treffen: Grounding Totem in der Tankgruppe, sonst Abstand."),
    ],
    "sehen": [
        ("strahl", "#69b4ff", "Blauer Strahl zu dir (Wild Spirit)", "Weg, bis der Spirit tot ist"),
        ("add", "#e6e6e6", "Spinnenform: Kokons auf fünf Spielern", "Flächenschaden auf die Kokons"),
        ("ring", "#a06be0", "Furcht in Rabenform", "Tremor Totem nach rund 15 Sekunden"),
        ("flaeche", "#7dff8a", "Riesige grüne Fläche (Assimilation)", "Sofort raus, sie heilt den Boss"),
        ("pfeil", "#ff6b5e", "Echse stürmt einen Spieler an", "Alle in der Nähe weg"),
    ],
    "rollen": {
        "tank": ["m:Boss in die Mitte des Raums ziehen und dort halten.",
                 "m:Dire Laceration (Rabe und Endphase): schwerer Schaden, 50 % weniger Heilung. Sofort wechseln.",
                 "m:Echse: Nur du darfst vom Kettenblitz getroffen werden. Bis zu zwei Schamanen mit Grounding Totem in deine Gruppe.",
                 "l:Nie auf andere Spieler treten."],
        "heil": ["m:Ab 85 % läuft Dreamfall: Schaden über Zeit auf alle bis zum Ende. Mana einteilen.",
                 "m:Spinne: Gift entfernen. Rabe: Die Furcht lässt sich auch als Magie entfernen.",
                 "m:Naturwiderstand dauerhaft: Totem oder Aspect of the Wild, dazu Magic Resistance Potion. Die stapelt in Forever.",
                 "l:Nicht am Raumrand stehen: Dort erscheinen die Spirits."],
        "nah": ["m:Spinne und Rabe: auf dem Boss sammeln.",
                "m:Echse: auf maximaler Reichweite auf deiner Seite, beim Ansturm weg vom Ziel.",
                "m:Spirits durch den Boss ziehen, dann cleaven.",
                "l:Nie gierig sein: Verfolgt dich ein Spirit, weg."],
        "fern": ["m:Echse: hinter dem Boss verteilen.",
                 "m:Jeden Spirit sofort mit DoTs belegen.",
                 "m:Raus aus Assimilation, sofort.",
                 "l:Nicht am Rand stehen, nicht auf den Tank treten."],
    },
    "klassen": {
        "schamane": "Ihr tragt die Endphase: Grounding Totem in der Tankgruppe, Tremor Totem gegen Furcht, Poison Cleansing Totem gegen Gift, Naturwiderstands-Totem.",
        "jaeger": "Aspect of the Wild für Naturwiderstand, falls Schamanen fehlen. DoTs auf jeden Spirit.",
        "priester": "Furcht in Rabenform entfernen (Magie). Fear Ward hilft.",
        "paladin": "Furcht in Rabenform entfernen (Magie), Gift in Spinnenform.",
        "druide": "Gift in Spinnenform entfernen.",
        "magier": "Flächenschaden auf die Kokons in Spinnenform.",
        "hexer": "DoTs auf jeden Spirit, sobald er erscheint.",
        "schurke": "Sapper Charges für die Spinnenformen unter 65 % aufheben.",
        "krieger": "Als Tank: Dire Laceration heißt sofort wechseln.",
    },
    "detail": """
<h4>Phase 1: Tierformen</h4>
<ol>
<li>Je 30 Sekunden eine Form, zufällig, aber nie zweimal hintereinander dieselbe. Den Boss in die Mitte ziehen.</li>
<li><b>Spinne:</b> alle auf dem Boss sammeln, Gift entfernen. Am Ende fünf Kokons auf Spielern: mit Flächenschaden öffnen, Sprengstoff ja, Sapper Charges für spätere Spinnen aufheben.</li>
<li><b>Dread Raven:</b> sammeln, Tremor Totem nach rund 15 Sekunden, Furcht auf fünf Spieler. Dire Laceration auf dem Tank: wechseln.</li>
<li><b>Thunder Lizard:</b> Fernkampf und Heiler verteilt hinter ihm. Er stürmt einen Spieler an: alle in der Nähe weg. Chain Lightning nur auf den Tank.</li>
</ol>
<h4>Ab 85 % und ab 65 %</h4>
<ol>
<li>Ab 85 % Dreamfall: Schaden über Zeit auf alle bis zum Ende. Seit dem Hotfix vom 10.12. 10 % schwächer.</li>
<li>Bei rund 65 % <b>Convoke the Spirits</b>: alle 8 Sekunden ein Wild Spirit am Rand.</li>
<li>Fünf Regeln: nie gierig sein, Debuffs im Blick, Spirits durch den Boss ziehen, Fernkampf DoTs sofort, weg vom Raumrand.</li>
</ol>
<h4>Ab 45 %: Wildform</h4>
<ol>
<li>15 Sekunden Zauber, dann Fähigkeiten aller Tierformen zusammen.</li>
<li><b>Assimilation</b>: drei riesige Flächen, die stark schaden und den Boss heilen. Sofort raus.</li>
<li>Der Tank hält ihn in der Mitte, das gibt mehr Platz für Spirits.</li>
</ol>
<p class="unsicher">Ab wann die Spirits kommen: Progress-Guide rund 65 %, Durchlauf-Video und ein Guide 60 %. Den passiven Schaden nennt ein Guide Dreamfall mit 65 bis 69 % des gesamten Schadens. Die Gilde im Progress-Guide spielte die Endphase mit drei Tanks, physischer Schaden wurde seitdem abgeschwächt.</p>
""",
}

REGELN = [
    ("dispel", "Entfernen nur mit Blick", "Fast jeder Boss hat einen Debuff zum Entfernen. Bei manchen sofort, bei manchen erst draußen, bei Kathris gar nicht. Steht bei jedem Boss."),
    ("raus", "Markiert heißt: raus", "Wer einen Debuff auf sich sieht, läuft aus der Gruppe. Wo er steht, bleibt meist eine Fläche liegen."),
    ("sammeln", "Gemeinsam umziehen", "Wird der Boden gefährlich, zieht der ganze Raid in dieselbe Richtung. Nie jeder für sich."),
    ("wechsel", "Böser Debuff auf dem Tank: Wechsel", "Das gilt laut Video bei fast jedem Boss, auch wenn es nicht eigens dasteht."),
    ("boden", "Flächen bleiben liegen", "Sterne, Pilze und Fallen verschwinden nicht. Deshalb am Rand ablegen."),
]

CHECK = [
    "<b>Aufstellung laut Progress-Guide:</b> zwei Tanks, dazu zwei DPS mit Tank-Ausrüstung für den Council (oder ein robuster Hexer), vier bis fünf Heiler. Priester und Druiden heilen hier am besten, weil der Schaden über Zeit kommt.",
    "<b>Klassen:</b> mindestens zwei Paladine, ein Moonkin oder Katzen-Druide, zwei bis vier Schamanen, mindestens ein Jäger (Tranquilizing Shot für den Council).",
    "<b>Weltbuffs</b> fallen beim Betreten des Raids weg. Vorher sammeln lohnt nicht.",
    "<b>Seit Donnerstag abgeschwächt</b> (Blizzard-Hotfixes vom 10. und 11.12.): Nahkampfschaden aller Gegner 25 % weniger, weniger Leben bei Bandalar, Ancient of Decay, Anara, Elder Minderel und den Horrors von Gloomlurker, Anara zusätzlich deutlich entschärft.",
    "<b>Kick-Liste</b> für Kathris (Shriek, mindestens zwei Unterbrecher) und später den Council (Tranquility, jedes Mal).",
    "<b>Drei Sektoren</b> für Kathris mit Raid-Markern setzen, je einer für jede Seelenwelle.",
    "<b>Jäger mit Pet</b> für die Fische vor Gharalis. Drei Perlenläufer bestimmen.",
    "<b>Entferner einteilen:</b> Magie (Priester, Paladin), Fluch (Magier, Druide), Gift (Druide, Paladin, Schamane), Krankheit (Priester, Paladin, Schamane). Bei Ancient of Decay genau einer.",
    "<b>Schutz je Boss heute:</b> Gharalis Natur (Säure, Miasma), Kathris Schatten, Time-Lost Battalion Feuer, Anara Schatten und Arkan. Später: Natur bei Bandalar, Ancient of Decay, Nythus und dem Wild King (dort zusätzlich Magic Resistance Potion).",
]
