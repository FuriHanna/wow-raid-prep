"""Inhalte der Raid-Prep Hyjal Summit (Version 2). Nur Daten, keine Logik."""

VIDEO = "https://youtu.be/itCVJvogAM0?t=%d"

KLASSEN = [
    ("krieger", "Krieger", "#C79C6E"), ("paladin", "Paladin", "#F58CBA"), ("jaeger", "Jäger", "#ABD473"),
    ("schurke", "Schurke", "#FFF569"), ("priester", "Priester", "#FFFFFF"), ("schamane", "Schamane", "#3D9BFF"),
    ("magier", "Magier", "#69CCF0"), ("hexer", "Hexenmeister", "#A99BE0"), ("druide", "Druide", "#FF7D0A"),
]
ROLLEN = [("tank", "Tank", "var(--tank)"), ("heil", "Heiler", "var(--heil)"),
          ("nah", "Nahkampf", "var(--nah)"), ("fern", "Fernkampf", "var(--fern)")]

BOSSE = [
    {
        "id": "bandalar", "nr": 1, "name": "Bandalar", "ort": "Pflichtboss · The Rootspire", "t": 81, "zeit": "01:21",
        "stufe": "leicht", "bild": "bandalar",
        "kurz": "Einfacher Einstieg mit festem Takt von 60 Sekunden: Treants, Wurzeln, Blitz. Rund 1,9 Millionen Leben, saubere Kills dauern 3 bis 3,5 Minuten.",
        "merk": [
            ("raus", "Blitz auf dir? RAUS.", "Heaven's Wrath markiert drei Spieler. Nach 5 bis 7 Sekunden knallt es im Umkreis von 10 Metern. Lauf weg von allen, auch von den anderen Markierten."),
            ("adds", "Die Bäume kommen zum Boss.", "Der zweite Tank holt jede Treant-Welle neben den Boss. Dort hauen alle sie mit Flächenschaden weg."),
            ("dispel", "Wurzeln sofort entfernen.", "Etwa fünf Spieler werden festgewurzelt. Priester und Paladine entfernen das sofort."),
        ],
        "sehen": [
            ("ring", "#9fd0ff", "Debuff Heaven's Wrath auf dir", "Sofort raus, 10 Meter weg von allen"),
            ("add", "#b08a5a", "Treants laufen herein", "Stehen bleiben. Sie kommen zum Boss"),
            ("wurzel", "#63d68b", "Du bist festgewurzelt", "Ruhig bleiben, die Heiler entfernen es"),
            ("kegel", "#ff6b5e", "Du stehst vor dem Boss", "Zur Seite. Vorn steht nur der Tank"),
        ],
        "rollen": {
            "tank": ["m:Haupttank: als Erster hinein, Boss an den Nordrand der Plattform, Gesicht nach außen.",
                     "m:Wild Slash trifft alle 20 Sekunden einen Kegel von 15 Metern vor ihm. Dort stehst nur du.",
                     "m:Zweiter Tank: jede Treant-Welle einsammeln (erste nach rund 20 Sekunden, dann jede Minute) und neben den Boss ziehen.",
                     "l:Den Boss nicht mehr drehen, wenn er einmal steht."],
            "heil": ["m:Vier bis fünf Heiler.",
                     "m:Wurzeln sofort entfernen (Magie: Priester und Paladine). Markierte zuerst, sie müssen laufen können.",
                     "m:Der Haupttank bekommt viel Schaden, bei langen Kills wird das Mana knapp.",
                     "l:Nicht im Kegel vor dem Boss stehen."],
            "nah": ["m:Seitlich oder hinter dem Boss stehen.",
                    "m:Treants mit Flächenschaden mitnehmen, sobald sie neben dem Boss stehen.",
                    "m:Mit Heaven's Wrath sofort raus aus dem Pulk.",
                    "l:Nicht den Treants entgegenlaufen. Manche Raids lassen Nahkämpfer wegen der Thorns Aura nur die Treants schlagen."],
            "fern": ["m:Locker über die Plattform verteilen.",
                     "m:Erst die Treants mit Flächenschaden, dann der Boss.",
                     "m:Mit Heaven's Wrath nach außen laufen, weg von den anderen Markierten.",
                     "l:Nie vor den Boss stellen."],
        },
        "klassen": {
            "krieger": "Als Schutz-Krieger den Boss am Nordrand nach außen drehen. Als Fury: Cleave und Whirlwind, sobald die Treants am Boss stehen.",
            "paladin": "Cleanse entfernt die Wurzeln. Als Schutz-Paladin sammelst du die Treants ein.",
            "jaeger": "Multi-Shot auf die Treants am Boss. Stell dich von Anfang an weit außen hin, dann ist dein Weg mit Markierung kurz.",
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
<li>Der Haupttank läuft zuerst hinein, zieht den Boss an den Nordrand der runden Plattform und dreht ihn nach außen. Alle anderen warten, bis er gedreht ist.</li>
<li><b>Force of Nature</b> nach rund 20 Sekunden, dann jede Minute: sechs bis sieben Treants laufen von außen herein.</li>
<li><b>Entangling Roots</b> rund 25 Sekunden später auf etwa fünf Spieler.</li>
<li><b>Heaven's Wrath</b> danach auf drei Spieler. Zwei Explosionen übereinander sind fast sicher tödlich.</li>
<li>Bei rund 10 % nur noch den Boss angreifen. Stirbt er, verschwinden alle Treants.</li>
</ol>
<p class="unsicher">Die Quellen zählen Wurzeln und Blitz verschieden (fünf und drei Spieler in zwei Quellen, je eine nennt nur den Tank oder einen Spieler). Thorns Aura: Schläge auf den Boss lösen Naturschaden aus, je nach Quelle auf den Schläger oder auf alle. In den Logs sind das 38 bis 44 % des Schadens am Raid. Ein Forenbericht nennt drei Stunden Wipes an diesem Boss, unterschätzt ihn nicht.</p>
""",
    },
    {
        "id": "gloomlurker", "nr": 2, "name": "Old Gloomlurker", "ort": "Norden · The Undergrove · Boss 1", "t": 187, "zeit": "03:07",
        "stufe": "leicht", "bild": "gloomlurker",
        "kurz": "Ein Kampf im Nebel. Niemand sieht weiter als knapp 30 Meter, und alle 44 Sekunden erscheint irgendwo ein Add, das dem ganzen Raid schadet, bis es stirbt. Rund 1,4 Millionen Leben, Kills in 2 bis 3,5 Minuten.",
        "merk": [
            ("ping", "Add da? PINGEN und hin.", "Etwa alle 44 Sekunden erscheint weit weg ein Horror (rund 75.000 Leben). Wer es sieht, pingt. Alle Schadensverursacher laufen hin und töten es."),
            ("kick", "Nie am Boss töten.", "In der Nähe des Bosses heilt der Nebel 10 % Leben pro Sekunde. Das Add stirbt dort, wo es erscheint."),
            ("mitte", "Der Boss bleibt in der Mitte.", "Der Tank bewegt ihn nicht. Fliegt der Tank weg, übernimmt sofort der zweite."),
        ],
        "sehen": [
            ("nebel", "#b9b5a4", "Heller Nebel, du siehst kaum etwas", "Bei der Gruppe bleiben, auf Pings achten"),
            ("ping", "#ffe36b", "Ping oder Marker im Nebel", "Hinlaufen und das Add töten"),
            ("pfeil", "#5aa7ff", "Der Tank fliegt weg (Mournful Blow)", "Zweiter Tank spottet sofort"),
            ("welle", "#ff6b5e", "Gruesome Wail, etwa alle 18 Sekunden", "Fernkämpfer: mehr als 30 Meter Abstand zum Boss"),
        ],
        "rollen": {
            "tank": ["m:Haupttank: Boss in die Beckenmitte, dort bleibt er den ganzen Kampf.",
                     "m:Zweiter Tank: nach jedem Mournful Blow (etwa alle 40 Sekunden) sofort spotten. Der Schlag löscht die Bedrohung des ersten Tanks.",
                     "m:Danach wieder zurücktauschen.",
                     "l:Den Boss nicht zum Add ziehen."],
            "heil": ["m:Fünf Heiler empfohlen.",
                     "m:Ein bis zwei bleiben beim Boss-Tank, die anderen laufen mit zum Add.",
                     "m:Solange ein Horror lebt, bekommt jeder laufend Schaden: Gruppenheilung.",
                     "l:Nicht allein im Nebel zurückbleiben. Wer weiter als 30 Meter weg ist, den sieht niemand."],
            "nah": ["m:Beim Ping zum Add rennen, töten, zurück zum Boss.",
                    "m:Ohne Add eng beim Boss stehen.",
                    "l:Nicht am Boss bleiben, solange ein Add lebt. Wer trödelt, hat zwei."],
            "fern": ["m:Mehr als 30 Meter vom Boss stehen, dann trifft Gruesome Wail (1.874 Schaden) nicht.",
                     "m:Dem Ping folgen und sofort aufs Add.",
                     "l:Das Add nicht zum Boss kiten."],
        },
        "klassen": {
            "krieger": "Als Tank: Nach Mournful Blow ist deine Bedrohung weg. Der andere spottet, du baust neu auf.",
            "paladin": "Als Heiler: Bleib bei deiner zugeteilten Gruppe. Im Nebel siehst du nur, wer nah bei dir steht.",
            "jaeger": "Hunter's Mark auf das Horror, dann sieht es im Nebel jeder. Du triffst es meist als Erster.",
            "schurke": "Sprint zum Add. Dort kurz voll draufgehen, dann zurück. Die großen Cooldowns gehören auf den Boss.",
            "priester": "Als Heiler: Bleib bei deiner zugeteilten Gruppe. Im Nebel siehst du nur, wer nah bei dir steht.",
            "schamane": "Als Heiler: Kettenheilung, solange ein Horror lebt. Bleib bei deiner Gruppe.",
            "magier": "Du stehst ohnehin weit weg vom Boss und erreichst das Add meist ohne langen Weg.",
            "hexer": "Deine DoTs auf dem Boss laufen weiter, während du auf das Add wechselst.",
            "druide": "Als Heiler: Bleib bei deiner zugeteilten Gruppe. Im Nebel siehst du nur, wer nah bei dir steht.",
        },
        "detail": """
<h4>Ablauf</h4>
<ol>
<li>Der Boss liegt im Wasser im Nebel. Bis zum Pull bleibt jeder aus dem Wasser, der Tank geht zuerst hinein.</li>
<li>Der Tank hält den Boss in der Mitte des Beckens und bewegt ihn nicht.</li>
<li><b>Beseech the Mists</b> (3 Sekunden Zauber, etwa alle 44 Sekunden): Ein Mist-Forgotten Horror erscheint weit weg vom Boss und kanalisiert Writhing Agony auf alle.</li>
<li>Steht das Horror noch, wenn das nächste kommt, sind es zwei.</li>
<li><b>Mournful Blow</b> stößt den Tank weg und löscht seine Bedrohung.</li>
</ol>
<p class="unsicher">Zwei Spielweisen in den Kills: Alle laufen zu jedem Add und zurück (drei Kill-Videos), oder zwei feste Gruppen mit eigenen Heilern (Gilde im Video). Vorher festlegen. Wen der Nebel am Boss genau heilt, prüft ein Guide noch, ein zweiter sagt: das Horror. Eine Quelle warnt: Wer im Kampf das Wasser verlässt, setzt den Boss zurück. Zum Add Foglurker gibt es drei Fassungen: großes Add mit eigenem Tank, kleine Nahkampf-Adds oder gar nicht erwähnt. Auf einem Standbild des Videos steht ein kleines Add namens Mistborn Ravager.</p>
""",
    },
    {
        "id": "gharalis", "nr": 3, "name": "Gharalis the Abyssal", "ort": "Norden · The Undergrove · Boss 2 · das Krokodil", "t": 290, "zeit": "04:50",
        "stufe": "leicht", "bild": "gharalis", "extra": "perlen",
        "kurz": "Erst muss das Krokodil aus dem Wasser gelockt werden. Im Kampf zieht der Tank es im Kreis, und am Ende zählt der Schaden auf den Geist Kathris, der aus ihm aufsteigt.",
        "merk": [
            ("wasser", "Grüner Debuff? Ab ins Wasser.", "Reeking Miasma lässt sich nicht entfernen. Raus aus der Gruppe, kurz ins Wasser, zurück. Blubbert das Wasser: sofort wieder raus."),
            ("boden", "Violette Fläche? Nicht hinein.", "Etwa alle 17 Sekunden spuckt das Krokodil eine Säurefläche. Der Tank zieht es im Kreis weiter, die Flächen bleiben liegen."),
            ("ziel", "Geist da? Alle drauf.", "Bei 0 % steigt Kathris aus dem Krokodil und ist rund 30 Sekunden angreifbar. Sobald sie auf 40 % ist, endet der Kampf."),
        ],
        "sehen": [
            ("ring", "#7dff8a", "Debuff Reeking Miasma auf dir", "Raus aus der Gruppe und ins Wasser"),
            ("wirbel", "#a06be0", "Violette Wirbelfläche am Boden", "Nicht hineinstellen"),
            ("geist", "#e8ecff", "Weißlicher Geist am toten Krokodil", "Ziel wechseln, voller Schaden"),
            ("welle", "#ff6b5e", "Boiling Scream, alle 19 bis 35 Sekunden", "Heiler: Cooldown. Rund die Hälfte des Schadens kommt hierher"),
            ("blase", "#9fd4ff", "Das Wasser blubbert", "Sofort raus aus dem Wasser"),
        ],
        "rollen": {
            "tank": ["m:Zwei Tanks. Das Krokodil langsam im Kreis ziehen.",
                     "m:Nach jedem Vicious Bite (9.841 Schaden plus Blutung) spottet der andere Tank.",
                     "m:Der zweite Tank nimmt Kathris auf, wenn sie erscheint, vor dem Kopf des gefallenen Krokodils.",
                     "l:Das Krokodil nicht durch die Gruppe drehen."],
            "heil": ["m:Vier bis fünf Heiler.",
                     "m:Für jeden Boiling Scream einen Heil-Cooldown einteilen: Treffer auf alle, danach 30 Sekunden Schaden.",
                     "m:Bevor Kathris bei 40 % flieht, alle voll heilen. Piercing Wail betäubt alle 8 Sekunden lang.",
                     "l:Reeking Miasma nicht entfernen wollen, das geht nicht."],
            "nah": ["m:Hinter dem Krokodil mitlaufen.",
                    "m:Mit Miasma weg von den anderen und kurz ins Wasser.",
                    "m:Erscheint der Geist, sofort das Ziel wechseln.",
                    "l:Nicht in die violetten Flächen und nicht vor den Kopf."],
            "fern": ["m:In der Mitte stehen, dann sind alle Wege kurz.",
                     "m:Erscheint der Geist, voller Schaden auf ihn.",
                     "m:Jäger: Pets ziehen die Fische beim Perlenholen weg.",
                     "l:Nicht ohne Miasma ins Wasser fallen."],
        },
        "klassen": {
            "krieger": "Als Tank: Nach jedem Vicious Bite abspotten lassen, die Blutung läuft 20 Sekunden.",
            "paladin": "Reeking Miasma kannst du nicht entfernen. Spar dir das Mana, der Spieler geht selbst ins Wasser.",
            "jaeger": "Dein Pet zieht vor dem Kampf einen Fischschwarm weit weg. Ohne Jäger-Pets ist das Perlenholen kaum machbar.",
            "schurke": "Nicht nach den Perlen schleichen: Die Fische sehen dich. Adrenaline Rush und Blade Flurry für das Geist-Fenster aufheben.",
            "priester": "Reeking Miasma kannst du nicht entfernen. Heb deine Gruppenheilung für Boiling Scream auf.",
            "schamane": "Naturwiderstands-Totem hilft gegen Säure und Miasma. Kettenheilung nach jedem Boiling Scream.",
            "magier": "Deine stärksten Zauber gehören ins Geist-Fenster.",
            "hexer": "Deine stärksten Zauber gehören ins Geist-Fenster. Gesundheitssteine helfen gegen den Dauerschaden.",
            "druide": "Reeking Miasma kannst du nicht entfernen. Heilung über Zeit vor jedem Boiling Scream auf die Gruppe.",
        },
        "detail": """
<h4>Vorher: Krokodil rufen</h4>
<ol>
<li>Auf der Plattform stehen vier Ständer, auf einem liegt schon eine Perle. Die anderen drei Perlen liegen im Wasser rund um die Arena.</li>
<li>Fische nicht bekämpfen: Sie kommen in Vierergruppen und töten einen Tank in Sekunden. Jäger-Pets ziehen sie weit weg.</li>
<li>Eine Perle hält etwa eine Minute. Drei Trupps gehen gleichzeitig los, nicht nacheinander.</li>
<li>Schleichen ist unzuverlässig, die Fische sehen Verstohlene.</li>
</ol>
<h4>Ablauf im Kampf</h4>
<ol>
<li><b>Krokodil:</b> Rotting Spit legt etwa alle 17 Sekunden eine Säurefläche (843 bis 1.031 Naturschaden pro Sekunde).</li>
<li><b>Boiling Scream</b> lässt sich nicht unterbrechen, der Schaden über Zeit nicht entfernen.</li>
<li><b>Geist:</b> Schaden auf Kathris bleibt zwischen den Fenstern erhalten. Danach steht das Krokodil wieder auf.</li>
<li>Die meisten Raids brauchen zwei Geist-Fenster, im Schnitt fünf Versuche je Gilde.</li>
</ol>
<p class="unsicher">Wohin mit Tränken und Cooldowns? Zwei Guides heben beides für den zweiten Krokodil-Durchgang auf. Die Gilde im Video wollte Kathris schon im ersten Fenster auf 40 % bringen, schaffte rund 50 % und brauchte zwei Durchgänge. Vorher festlegen. Ob der Tank das Krokodil im Kreis zieht oder es liegen bleibt und die Nahkämpfer die Seite wechseln, sagen die Quellen verschieden. Die Perlen beschreibt neben dem Video nur eine Quelle, die Ständer sind auf den Standbildern nicht zu erkennen.</p>
""",
    },
    {
        "id": "kathris", "nr": 4, "name": "Kathris the Haunted", "ort": "Norden · The Undergrove · Boss 3 · der Prüfstein", "t": 610, "zeit": "10:10",
        "stufe": "mittel", "bild": "kathris",
        "kurz": "Der Kampf startet mit Kathris bei 40 % Leben. Wenige Mechaniken, aber ein harter Schadenstest: Mit jedem Soul Tether kommt eine größere Welle Seelenklone (5, dann 8, dann 10 bis 12).",
        "merk": [
            ("kick", "Shriek IMMER kicken.", "Kommt alle 10 bis 15 Sekunden. Feste Reihenfolge mit drei bis fünf Unterbrechern. Geht einer durch, ist der ganze Raid stumm."),
            ("raus", "Soul Rip? Raus zum Sammelpunkt.", "Alle Markierten laufen in dieselbe Richtung weg vom Boss und stehen locker nebeneinander. Niemand entfernt Soul Rip."),
            ("ziel", "Seelen töten, bevor sie ankommen.", "Jede Seele, die den Boss erreicht, trifft den ganzen Raid mit 625 Schattenschaden pro Sekunde. Daran starben die meisten."),
        ],
        "sehen": [
            ("cast", "#c9a6ff", "Der Boss zaubert Shriek", "Kicken, wer dran ist"),
            ("ring", "#c9a6ff", "Debuff Soul Rip auf dir", "Raus zum Sammelpunkt, dann einen Schritt aus der Fläche"),
            ("geist", "#e8ecff", "Klone laufen zum Boss", "Flächenschaden, bevor sie ankommen"),
            ("kreis", "#5fd39a", "Der Boss kanalisiert Soul Tether", "Nahkampf: an den äußersten Rand der Trefferbox"),
        ],
        "rollen": {
            "tank": ["m:Zwei Tanks. Jeder Stapel Shrouding Bolt erhöht den nächsten Treffer um 100 %: Wechsel nach jedem Bolt.",
                     "m:Den Boss fest auf dem Podest in der Raummitte halten.",
                     "m:Der freie Tank hilft, die Seelen am Sammelpunkt zu binden.",
                     "l:Den Boss nicht verschieben, sonst stimmt der Sammelpunkt nicht mehr."],
            "heil": ["m:Drei bis vier Heiler.",
                     "m:Tortured Mind (7 bis 16 Spieler) sofort entfernen.",
                     "m:Heil-Cooldowns für Haunt: Schaden auf alle, 5 Sekunden lang.",
                     "l:Soul Rip NIE entfernen. Das schadet dir und ruft ein weiteres Add."],
            "nah": ["m:Kicks in fester Reihenfolge, niemand kickt doppelt.",
                    "m:Bei Soul Tether an den äußersten Rand der Trefferbox, sonst Furcht.",
                    "m:Seelen: zum Sammelpunkt, cleaven, zurück zum Boss.",
                    "l:Nicht am Boss bleiben, solange Seelen leben."],
            "fern": ["m:Dicht am Sammelpunkt stehen.",
                     "m:Flächenschaden auf die Seelen hat Vorrang vor dem Boss.",
                     "m:Mit Soul Rip raus zum Sammelpunkt, danach einen Schritt aus der Fläche.",
                     "l:Seelen nicht einzeln jagen: alle zusammen am Sammelpunkt."],
        },
        "klassen": {
            "krieger": "Pummel gehört in die Kick-Reihenfolge. Als Tank: Wechsel nach jedem Shrouding Bolt.",
            "paladin": "Hammer of Justice auf die Seelen. Holy Wrath trifft sie, es sind Untote.",
            "jaeger": "Multi-Shot und Volley auf die Seelen am Sammelpunkt.",
            "schurke": "Kick auf Shriek hat Vorrang vor allem anderen. Blade Flurry auf die Seelen. Auf dem Weg zum Boss: Sap auf die Humanoiden-Gruppen.",
            "priester": "Soul Rip nie entfernen. Fear Ward hilft gegen die Furcht. Mind Soothe hilft, Trash zu umgehen.",
            "schamane": "Earth Shock gehört in die Kick-Reihenfolge. Tremor Totem gegen die Furcht.",
            "magier": "Counterspell gehört in die Kick-Reihenfolge. Flächenschaden auf die Seelen. Bei Tortured Mind entfluchen.",
            "hexer": "Flächenschaden auf die Seelen am Sammelpunkt.",
            "druide": "Bei Tortured Mind entfluchen.",
        },
        "detail": """
<h4>Ablauf</h4>
<ol>
<li>Der Tank hält Kathris auf dem kleinen Podest in der Mitte des runden Saals. Vorher einen Sammelpunkt für die Seelen markieren.</li>
<li><b>Soul Tether</b> dauert 30 Sekunden. In dieser Zeit laufen alle lebenden Seelen zum Boss.</li>
<li><b>Soul Rip</b> markiert erst 5, dann 8, dann 10 bis 12 Spieler. Wenn der Debuff endet, entsteht am Standort ein Klon mit rund 34.000 Leben und eine violette Fläche.</li>
<li>Verlangsamen wirkt auf die Seelen nicht.</li>
<li><b>Haunt</b> ist Schaden auf alle, <b>Tortured Mind</b> ein Debuff auf vielen Spielern.</li>
</ol>
<h4>Trash auf dem Weg</h4>
<ol>
<li>Humanoiden-Gruppen lassen sich mit Sap (mehrere Schurken) und Mind Soothe umgehen.</li>
<li>Vorsicht bei der letzten Gruppe: Nach dem Kill erscheint dort ein Vogel zum Hinausfliegen. Wer aufsteigt, zieht die ausgelassene Gruppe. Im Video blieb der Raid im Kampf hängen und musste die Instanz verlassen.</li>
</ol>
<p class="unsicher">Wann Soul Tether kommt, sagen die Quellen verschieden: ein Guide nennt 30, 20 und 10 % Leben, im Video kommt es etwa alle 30 bis 45 Sekunden. Die dritte Welle ist die Wand. Zwei Wege aus den Kills, vorher festlegen: erst alle Seelen töten, dann den Boss (vier Kill-Videos, zwei Raids verloren beim Durchdrücken rund zehn Spieler), oder so viel Schaden machen, dass der Boss liegt, bevor die dritte Welle kommt (Gilde im Video). Ob sich die Seelen betäuben lassen, ist strittig: Video und ein Guide sagen ja, ein zweiter Guide sagt wahrscheinlich nicht. Ob Tortured Mind Magie oder Fluch ist, auch: beides bereithalten. Die Gilde im Video rechnet mit einer Abschwächung des Bosses.</p>
""",
    },
    {
        "id": "decay", "nr": 5, "name": "Ancient of Decay", "ort": "Osten · Verdant Labyrinth · Boss 1", "t": 1606, "zeit": "26:46",
        "stufe": "leicht", "bild": "decay",
        "kurz": "Ein Kampf um Platz und um schnelles Entfernen. Jede entfernte Krankheit legt ein Pilzfeld, und wer hineinläuft, steckt sich an. Rund 2 Millionen Leben, saubere Kills etwa 3,5 Minuten.",
        "merk": [
            ("rand", "Krank? Sofort zum RAND.", "Mycosis macht 515 Naturschaden pro Sekunde und tötet in etwa 15 Sekunden. Lauf an den Rand und ruf deinen Namen."),
            ("kick", "Nie im Pulk entfernen.", "Wo die Krankheit entfernt wird, wächst ein Pilzfeld. Mitten im Nahkampf steckt es alle an."),
            ("pilz", "Pilzfeld? Nicht drauf.", "Wer über ein Pilzfeld läuft, bekommt die Krankheit auch und legt das nächste Feld."),
        ],
        "sehen": [
            ("ring", "#7dff8a", "Debuff Mycosis auf dir", "Sofort zum Rand, Namen rufen"),
            ("pilz", "#8f3a36", "Rotbraunes Pilzfeld am Boden", "Nie betreten"),
            ("pfeil", "#f0c060", "Putrefaction: der Raid zieht um", "Mitlaufen, alle in dieselbe Richtung"),
            ("kegel", "#ff6b5e", "Du stehst vor dem Boss", "Zur Seite. Der Atem reicht 15 Meter"),
        ],
        "rollen": {
            "tank": ["m:Den Boss vom Raid weggedreht halten.",
                     "m:Rotting Breath (rund 3.400 Schaden) senkt deine erhaltene Heilung 30 Sekunden um 25 %.",
                     "m:Beim Umzug den Boss mitnehmen. Wechsel beim Tank-Debuff.",
                     "l:Den Boss nicht durch Pilzfelder ziehen."],
            "heil": ["m:Feste Reihenfolge der Entferner, mit Namen.",
                     "m:Krankheiten entfernen nur Priester, Schamanen und Paladine. Druiden nicht.",
                     "m:Erst entfernen, wenn der Spieler am Rand steht. Dann aber sofort.",
                     "l:Nie im Nahkampf-Pulk entfernen."],
            "nah": ["m:Mit Mycosis sofort raus an den Rand.",
                    "m:Auf die Füße schauen, bevor du läufst.",
                    "l:Nie am Boss entfernen lassen."],
            "fern": ["m:Nah am Rand der freien Fläche stehen, dann ist der Weg kurz.",
                     "m:Mit Mycosis an den Rand, Pilzfelder gehören dorthin.",
                     "l:Nicht quer durch den Raum laufen."],
        },
        "klassen": {
            "krieger": "Als Tank: Boss vom Raid wegdrehen. Nach dem Atem bekommst du 25 % weniger Heilung.",
            "paladin": "Du entfernst Krankheiten. Sprich die Reihenfolge mit den anderen Entfernern ab.",
            "jaeger": "Steh nah am Rand der freien Fläche. Naturwiderstand hilft: Mycosis und Sporen sind Natur.",
            "schurke": "Mit Mycosis Sprint zum Rand und Namen rufen. Ein Großer Naturschutztrank kauft dir Zeit.",
            "priester": "Du entfernst Krankheiten. Sprich die Reihenfolge mit den anderen Entfernern ab.",
            "schamane": "Du entfernst Krankheiten. Naturwiderstands-Totem stellen.",
            "magier": "Steh nah am Rand der freien Fläche, dann ist dein Weg mit Mycosis kurz.",
            "hexer": "Steh nah am Rand der freien Fläche, dann ist dein Weg mit Mycosis kurz.",
            "druide": "Krankheiten kannst du nicht entfernen. Sag es vorher an, damit niemand auf dich wartet.",
        },
        "detail": """
<h4>Ablauf</h4>
<ol>
<li>Vor dem Pull die Trash-Gruppe links der Arena töten. Das gibt Platz.</li>
<li><b>Mycosis</b> trifft mehrere Spieler, rund 17 Mal pro Kill.</li>
<li>Beginnt ein Pilz zu wirken (<b>Spore Explosion</b>, 5 Sekunden, rund 3.600 Schaden): weggehen.</li>
<li><b>Putrefaction:</b> Der ganze Raid zieht gemeinsam auf saubere Fläche, die Pilze entstehen auf den alten Plätzen.</li>
<li>Der Boss muss liegen, bevor der Raum voll ist. Putrid Strike trifft den Tank mit rund 3.300 bis 6.900.</li>
</ol>
<p class="unsicher">Neben dem Video gibt es nur eine Textquelle. Die Zeit ist knapp: In 15 Sekunden müssen Laufweg und Entfernen passen. Ein Forenbericht nennt 2,5 Stunden Wipes an diesem Boss.</p>
""",
    },
    {
        "id": "battalion", "nr": 6, "name": "Time-Lost Battalion", "ort": "Osten · Verdant Labyrinth · Boss 2", "t": 1761, "zeit": "29:21",
        "stufe": "mittel", "bild": "battalion", "bildtitel": "So läuft es (Lebensbalken der drei Bosse, drei Schritte in Schleife)",
        "kurz": "Drei Bosse, die sich abwechseln: Dämonenjäger Vaelorian, Riese Basaltus und Astraea. Jeder hat rund 820.000 bis 880.000 Leben. Wer gerade nicht dran ist, ist immun.",
        "merk": [
            ("wechsel", "Erst auf 35 % drücken, DANN wechseln.", "Fällt ein Boss auf rund 45 %, wird der nächste aktiv. Trotzdem bleiben alle auf dem alten, bis er bei 35 % immun wird."),
            ("kick", "Nie vor Basaltus stehen.", "Boulder Toss fliegt in seine Blickrichtung. Laut einem Guide tötet ein Treffer."),
            ("raus", "Bombe von Astraea? Weit weg.", "Ein Spieler bekommt den Debuff und legt ihn fern vom Raid ab. Dort entsteht eine große Fläche."),
        ],
        "sehen": [
            ("flaeche", "#ff8a3c", "Feuer unter dem Dämonenjäger", "Der Tank zieht ihn heraus, niemand steht drin"),
            ("kegel", "#ff6b5e", "Basaltus schaut dich an", "Weg da: Boulder Toss fliegt nach vorn"),
            ("wirbel", "#e04fc0", "Debuff von Astraea auf dir", "Weit weg vom Raid ablegen"),
            ("kugel", "#5fe0d0", "Türkise Leuchtkugeln fliegen", "Ausweichen, sie sind langsam"),
            ("ring", "#5aa7ff", "Astraea hat einen Schild", "Schild zerschlagen, er schadet allen"),
        ],
        "rollen": {
            "tank": ["m:Ein Guide rechnet mit vier Tanks: je einer pro Boss, einer für die Adds.",
                     "m:Wird der nächste Boss aktiv, sofort aufnehmen.",
                     "m:Den Dämonenjäger aus seinem Feuer ziehen.",
                     "m:Runde zwei: Vaelorian kommt mit alter Bedrohungsliste zurück und rennt auf die Heiler. Sofort spotten.",
                     "l:Basaltus nie zum Raid drehen."],
            "heil": ["m:Avalanche wirft alle hoch: danach Gruppenheilung.",
                     "m:Astraeas Schild schadet allen, bis er bricht.",
                     "m:Fel Kindling entfernen (nennt ein Guide).",
                     "l:Nicht vor Basaltus laufen."],
            "nah": ["m:Immer erst den alten Boss auf 35 % drücken, dann wechseln.",
                    "m:Adds jeder Phase mitcleaven.",
                    "l:Nie vor Basaltus stehen, nie im Feuer des Dämonenjägers."],
            "fern": ["m:Bei Metamorphosis locker verteilen.",
                     "m:Flächenschaden auf die Adds, die jeder neue Boss mitbringt.",
                     "m:Mit der Bombe von Astraea weit weg vom Raid.",
                     "l:Nicht in Blickrichtung von Basaltus stehen."],
        },
        "klassen": {
            "krieger": "Tanks werden hier gebraucht: Wer keinen Boss hat, nimmt die Adds.",
            "paladin": "Als Schutz-Paladin nimmst du die Adds jeder Phase.",
            "jaeger": "Multi-Shot und Volley auf die Adds.",
            "schurke": "Blade Flurry, wenn Adds am Boss stehen. Nie vor Basaltus.",
            "priester": "Gruppenheilung nach jeder Avalanche und solange Astraeas Schild steht.",
            "schamane": "Kettenheilung nach Avalanche. Ein Guide empfiehlt Feuerschutz.",
            "magier": "Flächenschaden auf die Adds jeder Phase.",
            "hexer": "Flächenschaden auf die Adds jeder Phase.",
            "druide": "Als Bär nimmst du einen der Bosse oder die Adds.",
        },
        "detail": """
<h4>Ablauf</h4>
<ol>
<li><b>Vaelorian</b> (Dämonenjäger): Feuer unter ihm, bei Metamorphosis fliegen Geschosse auf zufällige Spieler.</li>
<li>Bei rund 45 % wird <b>Basaltus</b> aktiv. Vaelorian wird auf 35 % gedrückt und ist dann immun.</li>
<li><b>Basaltus:</b> Boulder Toss in Blickrichtung, Avalanche wirft alle hoch.</li>
<li>Bei rund 45 % wird <b>Astraea</b> aktiv: Bombe auf einen Spieler, danach ein Schild, der dem ganzen Raid schadet, dazu Kugeln zum Ausweichen.</li>
<li>Fällt Astraea auf 45 %, kommt Vaelorian mit seinen restlichen 35 % zurück. Von da an stirbt einer nach dem anderen, ohne Überschneidung.</li>
</ol>
<p class="unsicher">Im Video ist der dritte Boss ein Drache, ein Guide nennt Astraea eine Arkanzauberin. Die vier Tanks nennt nur ein Guide, die Gilde im Video kam mit Haupttank und zweitem Tank für die Übergaben aus. Log-Kills dauerten 5:29 und 7:15 Minuten.</p>
""",
    },
    {
        "id": "sylvestris", "nr": 7, "name": "Sylvestris Dusksong", "ort": "Osten · Verdant Labyrinth · Boss 3", "t": 2010, "zeit": "33:30",
        "stufe": "mittel", "bild": "sylvestris",
        "kurz": "Eine Jägerin und ihr Greif Stormwraith teilen sich rund 2,8 Millionen Leben. Es zählt, wen ihr gerade angreift: Der jeweils andere nimmt fast keinen Schaden.",
        "merk": [
            ("ziel", "Greif landet? Ziel wechseln.", "Solange der Greif am Boden ist, nimmt Sylvestris 99 % weniger Schaden. Alle wechseln auf den Greif."),
            ("dispel", "Fluch in 10 Sekunden weg.", "Ruination löst nach 10 Sekunden 8.669 bis 10.075 Schattenschaden aus. Magier und Druiden entfluchen."),
            ("raus", "10 Meter Abstand.", "Der Greif springt zufällige Spieler an, Ricochet trifft bis zu 20 Spieler."),
        ],
        "sehen": [
            ("vogel", "#8fa3bd", "Der Greif landet", "Ziel wechseln: alle auf den Greif"),
            ("ring", "#c9a6ff", "Fluch Ruination auf jemandem", "In 10 Sekunden entfernen"),
            ("pfeil", "#ff6b5e", "Der Greif springt Spieler an", "10 Meter Abstand zueinander"),
            ("ziel", "#f0c060", "Sylvestris sitzt auf dem Greif", "Beide zusammen bekämpfen"),
        ],
        "rollen": {
            "tank": ["m:Charged Shot trifft den Tank sehr hart: Abwehr-Cooldowns bereithalten.",
                     "m:Der zweite Tank nimmt den Greif, sobald er landet.",
                     "l:Sylvestris nicht durch den Raid ziehen."],
            "heil": ["m:Ricochet trifft bis zu 20 Spieler mit 1.874 Schaden: Gruppenheilung.",
                     "m:Den Haupttank nach jedem Charged Shot sofort hochheilen.",
                     "m:Ruination ansagen, damit ein Magier oder Druide entflucht.",
                     "l:Nicht eng beieinander stehen."],
            "nah": ["m:Erst Sylvestris. Landet der Greif, sofort auf den Greif.",
                    "m:Sitzt sie auf dem Greif, trifft Flächenschaden beide.",
                    "l:Nicht auf Sylvestris bleiben, solange der Greif am Boden ist."],
            "fern": ["m:10 Meter Abstand zu den anderen.",
                     "m:Schaden über Zeit trifft den Greif auch, während er fliegt.",
                     "m:Magier und Druiden: Ruination entfluchen.",
                     "l:Nicht aufs falsche Ziel: 99 % weniger Schaden."],
        },
        "klassen": {
            "krieger": "Als Tank: Abwehr-Cooldown für Charged Shot. Der zweite Tank steht für den Greif bereit.",
            "magier": "Ruination ist ein Fluch: in 10 Sekunden entfernen. Das ist hier deine wichtigste Aufgabe.",
            "druide": "Ruination ist ein Fluch: in 10 Sekunden entfernen. Das ist hier deine wichtigste Aufgabe.",
            "hexer": "Deine DoTs treffen den Greif auch im Flug. Leg sie von Anfang an auf beide.",
            "priester": "Shadow Word: Pain trifft den Greif auch im Flug. Als Heiler: Gruppenheilung für Ricochet.",
            "schurke": "Ziel sofort wechseln, wenn der Greif landet. Blade Flurry, sobald Sylvestris aufsitzt.",
            "jaeger": "Du erreichst den Greif auch in der Luft. Halte Abstand zu den anderen.",
            "schamane": "Kettenheilung für Ricochet. Entfluchen kannst du nicht.",
            "paladin": "Entfluchen kannst du nicht. Halte den Tank durch Charged Shot am Leben.",
        },
        "detail": """
<h4>Ablauf</h4>
<ol>
<li>Beim Pull fliegt der Greif weg. Bis etwa 1:05 Minuten ist Sylvestris das Ziel.</li>
<li>Der Greif landet und stürmt zufällige Spieler an, etwa von 1:05 bis 1:50 Minuten ist er das Ziel.</li>
<li>Danach steigt Sylvestris auf den Greif, und beide Mechaniken laufen zusammen.</li>
<li>Kills dauern etwa 3:45 Minuten.</li>
</ol>
<p class="unsicher">Der Erzähler im Video ist bei diesem Boss unsicher und sagt selbst, er übersehe vielleicht etwas. Ob die Schadensminderung genau 99 % beträgt, sagt er mit Vorbehalt, ein Guide bestätigt die Zahl (Elune's Grace). Die Zeiten nennt nur ein Guide.</p>
""",
    },
    {
        "id": "anara", "nr": 8, "name": "Anara Chillwind", "ort": "Süden · Southern Peaks · Boss 1", "t": 918, "zeit": "15:18",
        "stufe": "schwer", "bild": "anara",
        "kurz": "Der schwerste Einstieg der drei Flügel, erst 63 Gilden hatten sie gelegt. Ein Tanz gegen den Uhrzeigersinn: Markierte legen am Rand ab, der ganze Raid rückt nach jedem Sternenregen ein Stück weiter. 1,6 Millionen Leben, keine Adds.",
        "merk": [
            ("rand", "Marke? Erst zum Rand.", "Lunar Mark trifft hart, aber wo sie entfernt wird, bleibt ein Stern liegen. Also erst zum Rand laufen, dann entfernen."),
            ("links", "Starfall: alle ein Stück weiter.", "Sterne fallen dorthin, wo Spieler gerade stehen. Alle gehen gemeinsam ein kleines Stück gegen den Uhrzeigersinn."),
            ("uhr", "Schnell töten.", "Nach etwa 2:15 Minuten kommt Singularity und zieht alle in die Mitte. Die schnellsten Kills liegen bei 2:10."),
        ],
        "sehen": [
            ("ring", "#bfe1ff", "Lunar Mark auf dir", "Zum Rand. Erst dort wird sie entfernt"),
            ("stern", "#e6f5ff", "Starfall wird gezaubert", "Alle ein Stück gegen den Uhrzeigersinn"),
            ("stern", "#9fc8ff", "Blauweißes Licht am Boden", "Nicht hineinlaufen"),
            ("ring", "#a06be0", "Umbral Mark auf dir (Phase 2)", "Noch weiter raus, sie zieht Nachbarn an"),
            ("sog", "#a06be0", "Singularity, nach etwa 2:15", "Der Boss sollte vorher tot sein"),
        ],
        "rollen": {
            "tank": ["m:Zwei Tanks. Boss am Rand der Mittelscheibe Stück für Stück gegen den Uhrzeigersinn ziehen.",
                     "m:Wer Lunar Fire oder Umbral Fire hat, trägt es aus der Gruppe. Der andere übernimmt.",
                     "l:Nicht schneller ziehen, als der Raid mitkommt."],
            "heil": ["m:Fünf Heiler empfohlen.",
                     "m:Marke erst entfernen, wenn der Spieler am Rand steht. Dann sofort, sie trifft hart.",
                     "l:Nie eine Marke im Nahkampf-Pulk entfernen."],
            "nah": ["m:Nach Starfall mit dem Boss mitrücken.",
                    "m:Mit Marke raus aus dem Pulk, bevor jemand sie entfernt.",
                    "l:Nicht auf dem alten Platz stehen bleiben."],
            "fern": ["m:Außen stehen. Marken am Rand ablegen.",
                     "m:Jede neue Marke ein Stück weiter in Laufrichtung, damit Platz bleibt.",
                     "l:Nicht durch liegende Sterne laufen."],
        },
        "klassen": {
            "paladin": "Du entfernst die Marken. Warte, bis der Spieler am Rand steht.",
            "priester": "Du entfernst die Marken. Warte, bis der Spieler am Rand steht.",
            "schurke": "Sprint für Umbral Mark aufheben: Der Sog hält dich sonst bei den anderen Markierten fest.",
            "magier": "Blinzeln bringt dich mit Marke schnell an den Rand.",
            "krieger": "Als Tank: Mit Lunar Fire oder Umbral Fire raus aus der Gruppe, der andere Tank übernimmt.",
            "jaeger": "Steh von Anfang an außen, dann ist dein Weg zum Rand kurz.",
            "hexer": "Steh von Anfang an außen, dann ist dein Weg zum Rand kurz.",
            "schamane": "Als Heiler: Hoher Schaden auf Markierte, bis die Marke weg ist.",
            "druide": "Als Heiler: Heilung über Zeit auf Markierte, während sie zum Rand laufen.",
        },
        "detail": """
<div class="toetet gold"><h4>Der Boss, an dem alle hingen</h4><p>In einer Stichprobe der ersten Nacht standen 95 Versuche gegen 3 Kills, im Schnitt 16 Versuche bis zum ersten Kill. Auch Echo wipte hier. Häufigste Todesursache in den längsten Wipes: Singularity (18), dann Starfall, Umbral Expulsion und Lunar Mark (je 9).</p></div>
<h4>Ablauf</h4>
<ol>
<li>Der Boss steht am Rand der erhöhten Mittelscheibe, Fernkämpfer außen. Alles wandert langsam gegen den Uhrzeigersinn.</li>
<li><b>Lunar Mark</b> auf mehrere Spieler. Am Platz des Entfernens bleibt ein Stern liegen, der wie Feuer wirkt.</li>
<li><b>Starfall</b> (2,5 Sekunden Zauber): 4.842 Arkanschaden im Umkreis von 3 Metern, an den Positionen einiger Spieler.</li>
<li>Der Boss springt in die Mitte: Schaden auf alle und drei Rückstöße.</li>
<li><b>Phase 2, Umbral Mark:</b> nur drei Spieler, aber der Debuff zieht Nachbarn an sich.</li>
</ol>
<p class="unsicher">Laut einem Guide entgeht man dem Mitte-Angriff und der Singularity, wenn man hinter der Rampe außer Sicht steht. Den Mitte-Angriff der zweiten Phase hat die Gilde im Video nicht gesehen, der Boss lag vorher.</p>
""",
    },
]

KURZ = [
    ("Süden · Southern Peaks", [
        {"id": "minderel", "name": "Elder Minderel", "ort": "Boss 2 im Flügel", "t": 1161, "zeit": "19:21", "bild": "minderel",
         "merk": "Erst den Bären heilen, dann die Bären-Druiden betäuben statt tanken.",
         "punkte": [
             "<b>Start:</b> Heiler heilen den freundlichen Bären voll. Erst dann fällt der Schild des Bosses.",
             "<b>Zwei Huntresses</b> getrennt tanken. Lunar Beam: Nahkämpfer raus. Bei 50 % kanalisiert sie Lunar Rage: weg von ihr und solange die andere angreifen.",
             "<b>Druid of the Claw</b> lässt sich nicht tanken (Einzeltreffer 30.000 bis 36.000), ist aber langsam. Alle drauf, Betäubungen aneinanderreihen.",
             "Fernkämpfer töten die Gegner auf den Eisplattformen links und rechts.",
             "<b>Boss:</b> Cyclone geht in seine Blickrichtung, ausweichen. Moonfire auf alle durchheilen. Tankwechsel bei Faerie Fire.",
         ]},
        {"id": "stillwind", "name": "Tracker Stillwind", "ort": "Boss 3 im Flügel", "t": 1439, "zeit": "23:59", "bild": "stillwind",
         "merk": "Wer von der Plattform gedrückt wird, ist sofort tot. Gegen den Wind laufen.",
         "punkte": [
             "<b>Sofort tot</b> ist, wer von der Plattform oder aus dem Raum gedrückt wird, auch am Eingang.",
             "<b>Howling Wind:</b> erst leichter, dann starker Schub. Gegen den Wind anlaufen, solange Zeit ist.",
             "<b>Multi-Shot:</b> Kegel auf einen zufälligen Spieler. Alle stehen nah am Boss, dann ist der Weg aus dem Kegel kurz.",
             "<b>Frostfallen</b> (Freezing Arrow) bleiben den ganzen Kampf liegen und frieren ein. Es werden immer mehr.",
             "<b>Serrated Barb</b> (2.226 bis 2.460 Schaden plus Blutung) ist die häufigste Todesursache: sofort heilen.",
             "Rund 2,3 Millionen Leben. Ab etwa 3:00 bis 3:22 Minuten wird er wütend, Kills dauern 3:40 bis 3:55.",
         ]},
    ]),
    ("Schluss · The Rootspire", [
        {"id": "council", "name": "Council of Thorns", "ort": "vier Bosse, ein Leben", "t": 2135, "zeit": "35:35", "bild": "council",
         "merk": "Vier Tanks, vier Bosse weit auseinander. Der Raid steht oben auf der Rampe.",
         "punkte": [
             "<b>Großer Sprung in der Schwierigkeit.</b> Vier Druiden teilen sich rund 2,5 Millionen Leben, je ein Tank pro Boss.",
             "<b>Hurricane</b> von Baelin Ashleaf trifft einen zufälligen Spieler extrem hart, Reichweite 40 Meter. Baelin bleibt unten, die anderen drei werden die Rampe hinaufgezogen.",
             "Unten bleiben nur sein Tank, ein paar Heiler sowie Jäger und Magier, die die Treants endlos kiten.",
             "Schaden auf den Feral-Druiden (Totenkopf). Seine Wut mit Tranquilizing Shot entfernen.",
             "Beim Heiler-Druiden jede Tranquility kicken. Die Zauber der Caster-Bossin per Sichtlinie brechen.",
         ]},
        {"id": "nythus", "name": "Nythus the Dreambound", "ort": "vorletzter Boss", "t": 2462, "zeit": "41:02", "bild": "nythus",
         "merk": "In Paaren verteilen, sechs Heiler, Ranken betäuben.",
         "punkte": [
             "Startet, sobald jemand ihn anspricht. Tank seitlich: <b>Breath of Decay</b> ist ein Frontalangriff, Tankwechsel alle zwei Stapel.",
             "<b>Emerald Lightning</b> springt von Spieler zu Spieler und wird mit jedem Sprung stärker. In Paaren oder Dreiergruppen verteilen, rund 15 Meter Abstand.",
             "<b>Crushing Brambles</b> fesseln Spieler und töten sie, wenn die Zeit abläuft. Betäuben setzt die Zeit zurück, dann töten.",
             "Bei voller Energie <b>Unstable Dream:</b> hoher Schaden auf alle, Heiler haben unbegrenzt Mana. Danach ist der Boss 10 Sekunden betäubt und nimmt doppelten Schaden.",
             "Die Gilde spielte sechs Heiler. Eine Zeitgrenze war nicht zu erkennen.",
         ]},
        {"id": "wildking", "name": "The Wild King", "ort": "Endboss, drei Phasen", "t": 2713, "zeit": "45:13", "bild": "wildking",
         "merk": "Wisps durch den Boss kiten. Erreicht eins sein Ziel, ist es ein Wipe.",
         "punkte": [
             "<b>Phase 1, Tierformen.</b> Rabe: Furcht auf vier bis fünf Spieler (Tremor Totem), Blutung auf dem Tank (Wechsel). Nashorn: stürmt einen Spieler an, raus aus dem Nahkampf. Spinne: webt fünf Spieler ein, alle stapeln und die Netze mit Flächenschaden öffnen.",
             "Viel Naturschaden: Dreamfall macht 65 bis 69 % des Schadens. Naturwiderstand und Totems lohnen sich.",
             "<b>Phase 2 ab 60 %:</b> Wisps verfolgen einen zufälligen Spieler. Erreicht eins sein Ziel, stirbt alles im Umkreis von 20 Metern.",
             "<b>Phase 3 ab 45 %:</b> keine Tierformen mehr, Furcht läuft weiter, grüne Flächen meiden, Gift entfernen.",
             "<b>Kettenblitz auf den Haupttank:</b> Tank weit weg vom Raid. Grounding Totem fängt ihn ab.",
         ]},
    ]),
]

REGELN = [
    ("dispel", "Entfernen nur mit Blick", "Fast jeder Boss hat einen Debuff zum Entfernen. Bei manchen sofort, bei manchen erst am Rand, bei Kathris gar nicht. Steht bei jedem Boss."),
    ("raus", "Markiert heißt: raus", "Wer einen Debuff auf sich sieht, läuft aus der Gruppe. Wo er steht, bleibt meist eine Fläche liegen."),
    ("sammeln", "Gemeinsam umziehen", "Wird der Boden gefährlich, zieht der ganze Raid ein Stück in dieselbe Richtung. Nie jeder für sich."),
    ("wechsel", "Böser Debuff auf dem Tank: Wechsel", "Das gilt laut Video bei fast jedem Boss, auch wenn es nicht eigens dasteht."),
    ("boden", "Flächen bleiben liegen", "Sterne, Pilze und Fallen verschwinden nicht. Deshalb am Rand ablegen."),
]

CHECK = [
    "<b>Weltbuffs</b> fallen beim Betreten des Raids weg. Vorher sammeln lohnt nicht.",
    "<b>Aufstellung:</b> zwei Tanks, vier bis fünf Heiler. Für Battalion und Council rechnet ein Guide mit vier Tanks, für Nythus mit sechs Heilern.",
    "<b>Entferner zählen:</b> Magie (Priester, Paladin), Krankheit (Priester, Paladin, Schamane), Fluch (Magier, Druide). Für Ancient of Decay braucht ihr mehrere Krankheits-Entferner.",
    "<b>Kick-Reihenfolge</b> für Kathris festlegen: drei bis fünf Unterbrecher, feste Abfolge.",
    "<b>Sammelpunkt</b> für die Seelen bei Kathris mit einem Raid-Marker setzen.",
    "<b>Jäger mit Pet</b> für die Fische vor Gharalis. Drei Perlenläufer bestimmen.",
    "<b>Schutztränke:</b> Natur (Bandalar, Gharalis, Ancient of Decay) und Schatten (Kathris). Fangen je 1.950 bis 3.250 Schaden ab.",
    "<b>Zwei Entscheidungen vorher treffen:</b> Gloomlurker (alle laufen zum Add oder zwei feste Gruppen) und Kathris (dritte Welle töten oder Boss vorher legen).",
]

ROUTE = [
    ("1", "Bandalar", "leicht", "Pflicht. 641 Gilden."),
    ("2", "Old Gloomlurker", "leicht", "Norden. 468 Gilden."),
    ("3", "Gharalis", "leicht", "Norden. 272 Gilden. Vorher Perlen holen."),
    ("4", "Kathris", "mittel", "Norden. 135 Gilden. Der Prüfstein."),
    ("5", "Ancient of Decay", "leicht", "Osten. 286 Gilden."),
    ("6", "Time-Lost Battalion", "mittel", "Osten. 131 Gilden."),
    ("7", "Sylvestris Dusksong", "mittel", "Osten. 92 Gilden."),
]

KILLS = [
    (None, "Bandalar", 641, "leicht"),
    ("Norden", "Gloomlurker", 468, "leicht"), (None, "Gharalis", 272, "leicht"), (None, "Kathris", 135, "mittel"),
    ("Osten", "Ancient of Decay", 286, "leicht"), (None, "Battalion", 131, "mittel"), (None, "Sylvestris", 92, "mittel"),
    ("Süden", "Anara", 63, "schwer"), (None, "Minderel", 41, "schwer"), (None, "Stillwind", 26, "schwer"),
    ("Schluss", "Council", 11, "sehrschwer"), (None, "Nythus", 9, "sehrschwer"), (None, "The Wild King", 4, "sehrschwer"),
]
