"""Raid-Prep je Klasse: was mitbringen, was die Klasse im Raid kann. Zahlen aus Wowhead-Tooltips für Forever."""

KLASSEN_PREP = {
    "krieger": {
        "rollen": "Tank oder Nahkampf",
        "mit": [
            ("Tank", "Flask of the Titans (+1.200 Leben), Elixir of the Phalanx (+400 Leben, +500 Rüstung), Greater Stoneshield Potion (+2.000 Rüstung für 2 Minuten), Savory Turtle Stew (+20 Ausdauer)."),
            ("Fury", "Elixir of the Mongoose oder Elixir of the Grizzly (je +25 auf den Hauptwert und +2 % kritische Treffer), Juju Power (+30 Stärke), Juju Might (+40 Angriffskraft, nur 10 Minuten), Mighty Rage Potion (45 bis 75 Wut und +60 Stärke für 20 Sekunden)."),
            ("Beide", "Dense Sharpening Stone oder Dense Weightstone (+8 Schaden), Major Healing Potion (1.313 bis 2.188 Leben)."),
        ],
        "kann": ["<b>Unterbrechen:</b> Pummel und Shield Bash, beide wie in Classic.",
                 "<b>Betäuben:</b> Concussion Blow (Talent, 5 Sekunden).",
                 "<b>Spott:</b> Taunt hat in Forever 8 Sekunden Abklingzeit."],
    },
    "paladin": {
        "rollen": "Heiler, Tank oder Nahkampf",
        "mit": [
            ("Heilig", "Flask of Distilled Wisdom (+2.000 Mana), Greater Cleric's Elixir (+40 Heilung), Greater Mageblood Elixir (20 Mana alle 5 Sekunden), Major Mana Potion (1.350 bis 2.250 Mana), Major Mender's Potion (+88 Heilzauber für 30 Sekunden)."),
            ("Schutz", "Flask of the Titans oder Flask of Supreme Power, Elixir of the Phalanx, Greater Stoneshield Potion, Major Mana Potion."),
            ("Vergelter", "Flask of Supreme Power (+150 Zauberschaden), Elixir of the Mongoose oder Grizzly, Juju Might, Dragonbreath Chili."),
        ],
        "kann": ["<b>Entfernen:</b> Cleanse nimmt Magie, Gift und Krankheit. Purify nimmt Gift und Krankheit.",
                 "<b>Betäuben:</b> Hammer of Justice. Holy Wrath betäubt bei Kathris viele Seelen auf einmal.",
                 "<b>Schutz-Paladin</b> tankt beim Council am besten Elder Sendariel: Consecration hat keine Zielgrenze.",
                 "<b>Nicht:</b> keine Unterbrechung, kein Entfluchen."],
    },
    "jaeger": {
        "rollen": "Fernkampf",
        "mit": [
            ("Schaden", "Elixir of the Mongoose oder Elixir of Cunning (+25 Beweglichkeit und Intelligenz), Swiftstrike Steak (+20 Beweglichkeit) oder Mightfish Steak (+40 Angriffskraft), Major Frenzy Potion (+80 Angriffskraft für 30 Sekunden)."),
            ("Mana", "Major Mana Potion und Demonic Rune."),
            ("Fläschchen", "Die Guides sind uneins: Flask of the Titans oder Flask of Distilled Wisdom. Einer hält ein Fläschchen für verzichtbar."),
        ],
        "kann": ["<b>Tranquilizing Shot</b> entfernt einen Raserei-Effekt: beim Council Tiger's Lust von Baelin Ashleaf. Das Buch dafür droppt laut Progress-Guide bei Tracker Stillwind.",
                 "<b>Pet:</b> zieht vor Gharalis die Fische weg.",
                 "<b>Hunter's Mark</b> macht das Add bei Gloomlurker im Nebel sichtbar.",
                 "<b>Freezing Trap</b> hat in Forever 30 Sekunden Abklingzeit."],
    },
    "schurke": {
        "rollen": "Nahkampf",
        "mit": [
            ("Dauerhaft", "Flask of the Titans, Elixir of the Mongoose, Juju Power, Juju Might, Elixir of the Phalanx."),
            ("Waffen", "Instant Poison in der Haupthand, Deadly Poison in der Nebenhand, dazu je ein Stein. Gift und Stein stapeln in Forever."),
            ("Energie", "Thistle Tea: sofort 100 Energie, 5 Minuten Abklingzeit."),
        ],
        "kann": ["<b>Unterbrechen:</b> Kick sperrt die Zauberschule 5 Sekunden. Bei Kathris deine wichtigste Taste.",
                 "<b>Betäuben:</b> Kidney Shot und Cheap Shot.",
                 "<b>Sap</b> bricht in Forever die Verstohlenheit nicht, trifft aber nur ein Ziel gleichzeitig."],
    },
    "priester": {
        "rollen": "Heiler oder Fernkampf",
        "mit": [
            ("Heiler", "Flask of Distilled Wisdom (+2.000 Mana), Greater Cleric's Elixir (+40 Heilung), Greater Mageblood Elixir (20 Mana alle 5 Sekunden), Major Mana Potion, Major Mender's Potion (+88 Heilzauber für 30 Sekunden), Sage's Tea."),
            ("Schatten", "Flask of Supreme Power (+150 Zauberschaden), Elixir of Shadow Power (+40 Schattenschaden), Greater Arcane Elixir (+35 Zauberschaden), Major Spellblasting Potion (+47 Zauberschaden für 30 Sekunden), Baked Salmon (+28 Zauberschaden)."),
            ("Waffe", "Als Heiler ein Mana-Öl (Lesser Mana Oil: 10 Mana alle 5 Sekunden und +20 Heilung), als Schatten Wizard Oil (+24 Zauberschaden)."),
        ],
        "kann": ["<b>Entfernen:</b> Dispel Magic (Magie), Cure Disease und Abolish Disease (Krankheit).",
                 "<b>Fear Ward</b> hält in Forever 3 Minuten und hat 3 Minuten Abklingzeit.",
                 "<b>Mind Soothe</b> hilft, Trash zu umgehen.",
                 "<b>Silence</b> (Schatten-Talent) unterbricht in Forever für 3 Sekunden."],
    },
    "schamane": {
        "rollen": "Heiler, Nahkampf oder Fernkampf",
        "mit": [
            ("Heiler", "Flask of Distilled Wisdom, Greater Cleric's Elixir, Greater Mageblood Elixir, Major Mana Potion, Major Mender's Potion, Sage's Tea, ein Mana-Öl."),
            ("Verstärker", "Flask of Supreme Power, Elixir of the Mongoose oder Grizzly, Major Frenzy Potion, Mightfish Steak (+40 Angriffskraft)."),
            ("Elementar", "Flask of Supreme Power, Elixir of Nature Power (+40 Naturschaden), Greater Arcane Elixir, Baked Salmon, Wizard Oil."),
        ],
        "kann": ["<b>Unterbrechen:</b> Earth Shock, 6 Sekunden Abklingzeit.",
                 "<b>Entfernen:</b> Gift und Krankheit, auch per Totem. Die Reinigungstotems halten in Forever 5 Minuten und reichen 30 Meter.",
                 "<b>Tremor Totem</b> gegen Furcht (Kathris, The Wild King), <b>Grounding Totem</b> gegen den Kettenblitz beim Wild King.",
                 "<b>Nicht:</b> keine Magie bei Mitspielern, kein Entfluchen."],
    },
    "magier": {
        "rollen": "Fernkampf",
        "mit": [
            ("Schaden", "Flask of Supreme Power (+150 Zauberschaden), Greater Arcane Elixir (+35 Zauberschaden, 1 Stunde), Major Spellblasting Potion (+47 Zauberschaden für 30 Sekunden), Baked Salmon (+28 Zauberschaden)."),
            ("Mana", "Greater Mageblood Elixir (20 Mana alle 5 Sekunden), Major Mana Potion, Mana Ruby."),
            ("Waffe", "Wizard Oil (+24 Zauberschaden) oder Brilliant Wizard Oil (+36 Zauberschaden, +1 % kritische Treffer), je nach Guide."),
        ],
        "kann": ["<b>Unterbrechen:</b> Counterspell sperrt die Zauberschule 10 Sekunden.",
                 "<b>Entfluchen:</b> Remove Lesser Curse, in Forever auch gegen Banes. Wichtig bei Sylvestris und Kathris.",
                 "<b>Kontrolle:</b> Frost Nova und Verlangsamen halten die Treants beim Council fest."],
    },
    "hexer": {
        "rollen": "Fernkampf",
        "mit": [
            ("Schaden", "Flask of Supreme Power (+150 Zauberschaden), Elixir of Shadow Power (+40 Schattenschaden), Greater Arcane Elixir (+35 Zauberschaden), Major Spellblasting Potion, Baked Salmon."),
            ("Mana", "Demonic Rune (900 bis 1.500 Mana für 600 bis 1.000 Leben), Greater Mageblood Elixir."),
            ("Waffe", "Wizard Oil (+24 Zauberschaden)."),
        ],
        "kann": ["<b>Gesundheitssteine</b> für den ganzen Raid vor dem ersten Pull.",
                 "<b>Soulstone</b> auf einen Heiler.",
                 "<b>Curse of the Elements</b> senkt in Forever die Magieresistenz um 30 und erhöht Magieschaden um 4 %.",
                 "<b>Schaden über Zeit</b> trifft Ziele, die andere nicht erreichen (der Greif bei Sylvestris)."],
    },
    "druide": {
        "rollen": "Heiler, Tank, Nahkampf oder Fernkampf",
        "mit": [
            ("Heiler", "Flask of Distilled Wisdom, Greater Mageblood Elixir, Greater Cleric's Elixir, Major Mana Potion, Sage's Tea, Lesser Mana Oil."),
            ("Bär", "Flask of the Titans, Elixir of the Phalanx, Greater Stoneshield Potion (+2.000 Rüstung), Savory Turtle Stew, Mighty Rage Potion."),
            ("Katze und Mondkin", "Katze: Elixir of the Mongoose oder Grizzly, Juju Might, Major Frenzy Potion. Mondkin: Flask of Supreme Power, Greater Arcane Elixir, Elixir of Nature Power (+40 Naturschaden)."),
        ],
        "kann": ["<b>Entfluchen:</b> Remove Curse, in Forever auch gegen Banes. Wichtig bei Sylvestris und Kathris.",
                 "<b>Gift entfernen:</b> Abolish Poison (The Wild King, Phase 3).",
                 "<b>Feral Charge</b> unterbricht in Forever Zauber (Talent).",
                 "<b>Nicht:</b> keine Magie, keine Krankheit. Bei Ancient of Decay kannst du Mycosis nicht entfernen."],
    },
}
