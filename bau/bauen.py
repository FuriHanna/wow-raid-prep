"""Baut die Raid-Prep-Seite (Version 3) aus daten.py, klassen.py und den Schaubildern.

Aufruf: py -3 -I -X utf8 bau/bauen.py <zieldatei.html>
Schreibt außerdem style.css neben die Zieldatei.
"""
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.dirname(HIER)
sys.path.insert(0, HIER)

from daten import (BOSSE, CHECK, GRUPPEN, KILLS, KILLS_STAND, KLASSEN, REGELN, ROLLEN,  # noqa: E402
                   VIDEO, VIDEO2)
from klassen import KLASSEN_PREP  # noqa: E402

VERSION = "3.1"
REIHENFOLGE = [bid for _, _, _, ids in GRUPPEN for bid in ids]
HEUTE = GRUPPEN[0][3]
DANACH = GRUPPEN[1][3]

ICONS = {
    "raus": '<circle cx="8" cy="12" r="4"/><path d="M13 12h8m-3-3 3 3-3 3"/>',
    "sammeln": '<circle cx="12" cy="12" r="2.5"/><path d="M2 12h6m-2-2 2 2-2 2M22 12h-6m2-2-2 2 2 2M12 2v6m-2-2 2 2 2-2"/>',
    "dispel": '<path d="M12 3v5m0 8v5M3 12h5m8 0h5M6 6l3 3m6 6 3 3M18 6l-3 3M6 18l3-3"/>',
    "kick": '<circle cx="12" cy="12" r="8.5"/><path d="M6 6l12 12"/>',
    "adds": '<circle cx="7" cy="9" r="3"/><circle cx="17" cy="9" r="3"/><circle cx="12" cy="17" r="3"/>',
    "wechsel": '<path d="M4 8h15m-3-3 3 3-3 3M20 16H5m3-3-3 3 3 3"/>',
    "wasser": '<path d="M12 3c4 5 6 8 6 11a6 6 0 0 1-12 0c0-3 2-6 6-11z"/>',
    "boden": '<path d="M12 4 21 20H3z"/><path d="M12 10v5m0 2.4v.2"/>',
    "ziel": '<circle cx="12" cy="12" r="7"/><path d="M12 2v5m0 10v5M2 12h5m10 0h5"/>',
    "mitte": '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="2.5" fill="currentColor"/>',
    "ping": '<path d="M12 21s-6-6.5-6-11a6 6 0 0 1 12 0c0 4.5-6 11-6 11z"/><circle cx="12" cy="10" r="2"/>',
    "rand": '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M8 12h10m-3-3 3 3-3 3"/>',
    "links": '<path d="M5 12a7 7 0 1 0 2.4-5.3"/><path d="M7 2.5V7h4.5"/>',
    "uhr": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7v5l3 2"/>',
    "pilz": '<path d="M3.5 12a8.5 6.5 0 0 1 17 0z"/><path d="M10 12v7h4v-7"/>',
    "wind": '<path d="M3 8h11a3 3 0 1 0-3-3M3 12h15a3 3 0 1 1-3 3M3 16h8"/>',
}


def ic(name):
    return '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % ICONS[name]


def lies(*teile):
    with open(os.path.join(*teile), encoding="utf-8") as f:
        return f.read()


def swatch(typ, farbe):
    """Kleines Sinnbild für die Kacheln 'Du siehst, du tust'. Schematisch, keine Abbildung aus dem Spiel."""
    spieler = '<circle cx="24" cy="24" r="7" fill="#cfd8d3" stroke="#08110e" stroke-width="1.5"/>'
    boss = '<circle cx="24" cy="24" r="9" fill="#c0392b" stroke="#ffd7a0" stroke-width="1.5"/>'
    formen = {
        "ring": '<circle cx="24" cy="24" r="15" fill="none" stroke="%s" stroke-width="4"/>%s' % (farbe, spieler),
        "add": '<circle cx="14" cy="18" r="6" fill="{0}"/><circle cx="32" cy="16" r="6" fill="{0}"/><circle cx="24" cy="33" r="6" fill="{0}"/>'.format(farbe),
        "wurzel": '%s<path d="M12 40c4-6 2-10 8-12m16 12c-4-6-2-10-8-12M24 44V32" stroke="%s" stroke-width="3" fill="none" stroke-linecap="round"/>' % (spieler, farbe),
        "kegel": '<path d="M24 26 6 4h36z" fill="%s" opacity=".45"/><circle cx="24" cy="32" r="9" fill="#c0392b" stroke="#ffd7a0" stroke-width="1.5"/>' % farbe,
        "nebel": '<rect x="3" y="3" width="42" height="42" rx="8" fill="%s" opacity=".75"/><circle cx="24" cy="24" r="11" fill="#22382c" stroke="#5fd39a" stroke-dasharray="3 3"/>' % farbe,
        "ping": '<circle cx="24" cy="24" r="16" fill="none" stroke="{0}" stroke-width="2"/><circle cx="24" cy="24" r="9" fill="none" stroke="{0}" stroke-width="3"/><circle cx="24" cy="24" r="3" fill="{0}"/>'.format(farbe),
        "pfeil": '<path d="M8 24h28m-9-9 9 9-9 9" fill="none" stroke="%s" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>' % farbe,
        "welle": '%s<circle cx="24" cy="24" r="14" fill="none" stroke="%s" stroke-width="2.5"/><circle cx="24" cy="24" r="20" fill="none" stroke="%s" stroke-width="1.5" opacity=".6"/>' % (boss, farbe, farbe),
        "wirbel": '<ellipse cx="24" cy="26" rx="19" ry="13" fill="{0}" opacity=".55"/><path d="M14 26a10 6 0 0 1 20 0 6 4 0 0 1-12 0" fill="none" stroke="{0}" stroke-width="2.5"/>'.format(farbe),
        "flaeche": '<ellipse cx="24" cy="26" rx="19" ry="13" fill="%s" opacity=".7"/>' % farbe,
        "geist": '<path d="M14 40V20a10 10 0 0 1 20 0v20l-5-4-5 4-5-4z" fill="%s" stroke="#a06be0" stroke-width="2"/><circle cx="20" cy="20" r="2" fill="#333"/><circle cx="28" cy="20" r="2" fill="#333"/>' % farbe,
        "blase": '<circle cx="16" cy="30" r="7" fill="none" stroke="{0}" stroke-width="2.5"/><circle cx="31" cy="20" r="9" fill="none" stroke="{0}" stroke-width="2.5"/><circle cx="33" cy="38" r="4" fill="none" stroke="{0}" stroke-width="2.5"/>'.format(farbe),
        "cast": '<circle cx="24" cy="18" r="9" fill="#c0392b" stroke="#ffd7a0" stroke-width="1.5"/><rect x="6" y="39" width="36" height="6" rx="3" fill="#222"/><rect x="6" y="39" width="24" height="6" rx="3" fill="%s"/>' % farbe,
        "kreis": '%s<circle cx="24" cy="24" r="18" fill="none" stroke="%s" stroke-width="3" stroke-dasharray="4 4"/>' % (boss, farbe),
        "pilz": '<ellipse cx="24" cy="28" rx="20" ry="13" fill="{0}" stroke="#4a1a1a" stroke-width="2"/><circle cx="16" cy="26" r="2.5" fill="#d9a09a"/><circle cx="27" cy="31" r="2.5" fill="#d9a09a"/><circle cx="31" cy="23" r="2.5" fill="#d9a09a"/>'.format(farbe),
        "stern": '<path d="M24 5 28.6 17.5 42 17.5 31.2 25.6 35 39 24 31 13 39 16.8 25.6 6 17.5 19.4 17.5Z" fill="%s" stroke="#7fc4ff" stroke-width="1.5"/>' % farbe,
        "sog": '<circle cx="24" cy="24" r="6" fill="{0}"/><path d="M6 24h8m28 0h-8M24 6v8m0 28v-8" stroke="{0}" stroke-width="3.5" stroke-linecap="round"/><path d="M11 21l3 3-3 3M37 21l-3 3 3 3M21 11l3 3 3-3M21 37l3-3 3 3" fill="none" stroke="{0}" stroke-width="2"/>'.format(farbe),
        "kugel": '<circle cx="15" cy="18" r="6" fill="{0}"/><circle cx="33" cy="26" r="6" fill="{0}"/><circle cx="19" cy="36" r="5" fill="{0}" opacity=".7"/>'.format(farbe),
        "vogel": '<path d="M4 20c8-8 14-4 20 4 6-8 12-12 20-4-8 0-12 6-20 16C16 26 12 20 4 20z" fill="%s" stroke="#e6efe9" stroke-width="1.5"/>' % farbe,
        "ziel": '<circle cx="24" cy="24" r="14" fill="none" stroke="{0}" stroke-width="3"/><path d="M24 4v10m0 20v10M4 24h10m20 0h10" stroke="{0}" stroke-width="3"/><circle cx="24" cy="24" r="4" fill="{0}"/>'.format(farbe),
        "regen": '<g stroke="{0}" stroke-width="2.5" stroke-linecap="round"><path d="M12 6v12m-3-3 3 3 3-3"/><path d="M24 14v12m-3-3 3 3 3-3"/><path d="M36 6v12m-3-3 3 3 3-3"/></g><ellipse cx="24" cy="38" rx="18" ry="6" fill="{0}" opacity=".45"/>'.format(farbe),
        "blitz": '<circle cx="8" cy="36" r="5" fill="#cfd8d3"/><circle cx="40" cy="12" r="5" fill="#cfd8d3"/><path d="M12 33 22 24 18 22 28 14 26 13 36 14" fill="none" stroke="%s" stroke-width="3" stroke-linejoin="round"/>' % farbe,
        "strahl": '<circle cx="10" cy="10" r="6" fill="#e6f2ff" stroke="{0}" stroke-width="2"/><path d="M14 14 32 32" stroke="{0}" stroke-width="3"/><circle cx="36" cy="36" r="7" fill="#cfd8d3" stroke="#08110e" stroke-width="1.5"/>'.format(farbe),
    }
    return '<svg viewBox="0 0 48 48" aria-hidden="true">%s</svg>' % formen[typ]


STUFEN = {"leicht": ("leicht", "#5fd39a"), "mittel": ("mittel", "#f0c060"),
          "schwer": ("schwer", "#ff9a4c"), "sehrschwer": ("sehr schwer", "#ff6b5e")}


def stufe(bid):
    anteil = KILLS[bid] / float(KILLS["bandalar"])
    if anteil >= 0.4:
        return "leicht"
    if anteil >= 0.1:
        return "mittel"
    if anteil >= 0.02:
        return "schwer"
    return "sehrschwer"


# Korrekturen an Schritt-Texten der aus Version 1 übernommenen Schaubilder
BILD_ERSATZ = {
    "Krokodil bei 0 %: Geist Kathris erscheint. Alles zünden, Ziel 40 %.":
        "Krokodil bei 0 %: Der Geist Kathris fliegt in die Mitte. Voller Schaden, unter 40 % ist der Kampf vorbei.",
    "Der Tank zieht das Krokodil im Kreis. Vor ihm bleiben lila Pfützen liegen.":
        "Säureflächen bleiben liegen. Stören sie, zieht der Tank das Krokodil ein Stück weiter.",
    "Horror tot, zurück zum Boss. Nie am Boss bekämpfen, dort heilt es sich.":
        "Horror tot, zurück zum Boss. Der Boss kommt nie in 30 Meter Nähe des Horrors.",
    "Die Sicht bricht ein. Jede Gruppe sieht nur noch den eigenen Kreis.":
        "Nebel: Die Sicht reicht nur 24 Meter. Der Boss bleibt fest in der Mitte.",
    "Debuff weg, zurück auf Position. Wurzeln sofort dispellen.":
        "Debuff weg, zurück auf Position. Wurzeln sofort entfernen.",
}


def bild(name):
    pfad = os.path.join(HIER, "bilder", name + ".html")
    if not os.path.exists(pfad):
        return ""
    text = lies(pfad)
    for alt, neu in BILD_ERSATZ.items():
        text = text.replace(alt, neu)
    return text


# Nur Bilder, auf denen der Boss wirklich zu erkennen ist
FOTOS = {
    "gloomlurker": "Old Gloomlurker: ein Riese aus Moos und Farn im Nebel",
    "gharalis": "Gharalis, der Basilisk: grünes Krokodil mit roten Rückenstacheln",
    "decay": "Ancient of Decay: Baumriese aus Rinde und Holzplatten, von oben",
    "battalion": "Astraea, einer der drei Bosse: graue Mottenflügel",
    "sylvestris": "Sylvestris Dusksong: Stachelhelm und blaugrüne Federflügel",
    "minderel": "Ala'ro, der Bär, den die Heiler voll heilen",
    "nythus": "Nythus: ein Baumriese, hier Hand und Stamm",
    "wildking": "The Wild King in einer seiner Tierformen",
    "council": "Die vier Druiden des Council of Thorns",
}


def foto(b_id):
    pfad = os.path.join(WURZEL, "bilder", "boss-%s.jpg" % b_id)
    if b_id not in FOTOS or not os.path.exists(pfad):
        return ""
    return ('<figure class="foto"><img src="bilder/boss-%s.jpg" width="640" height="360" '
            'alt="%s"><figcaption>%s</figcaption></figure>') % (b_id, FOTOS[b_id], FOTOS[b_id])


def rollen_block(b):
    teile = []
    for key, name, _ in ROLLEN:
        punkte = ['<li class="%s">%s</li>' % (p[0], p[2:]) for p in b["rollen"][key]]
        teile.append('<div class="job %s"><h4>%s</h4><ul>%s</ul></div>' % (key, name, "".join(punkte)))
    return '<div class="jobs">%s</div>' % "".join(teile)


def klassen_block(b):
    zeilen = ['<p data-k="%s" style="--kc:%s"><b>%s:</b> %s</p>' % (key, farbe, name, b["klassen"][key])
              for key, name, farbe in KLASSEN if key in b["klassen"]]
    return '<details class="ktipp"><summary>Tipps je Klasse (%d)</summary>%s</details>' % (len(zeilen), "".join(zeilen))


def boss_karte(bid, nr):
    b = BOSSE[bid]
    st_name, st_farbe = STUFEN[stufe(bid)]
    merk = "".join('<li>%s<div><b>%s</b><span>%s</span></div></li>' % (ic(i), t, x) for i, t, x in b["merk"])
    sehen = "".join('<div class="st">%s<div><small>Du siehst: %s</small><b>%s</b></div></div>' % (swatch(t, f), s, tu)
                    for t, f, s, tu in b["sehen"])
    bossfoto = foto(b["bild"])
    if bossfoto:
        kopf = ('<div class="oben"><div>%s</div><div><p class="block-t">Merk dir drei Dinge</p>'
                '<ul class="merk">%s</ul></div></div>') % (bossfoto, merk)
    else:
        kopf = '<div><p class="block-t">Merk dir drei Dinge</p><ul class="merk drei">%s</ul></div>' % merk
    extra = ""
    if b.get("extra"):
        extra = ('<div class="oben"><div><p class="block-t">Vorher: so kommt das Krokodil</p>'
                 '<p class="kurz" style="font-size:15.5px">Ohne die drei Perlen gibt es keinen Kampf. Das Wasser ist tödlich, '
                 'solange die Fische da sind. Drei Läufer und die Jäger vorher bestimmen.</p></div>%s</div>' % bild(b["extra"]))
    schaubild = bild(bid)
    if schaubild:
        mitte = ('<div class="oben"><div><p class="block-t">%s</p>%s</div>'
                 '<div><p class="block-t">Du siehst das, du tust das</p><div class="sehen">%s</div></div></div>') % (
            b.get("bildtitel", "So läuft es (Blick von oben, drei Schritte in Schleife)"), schaubild, sehen)
    else:
        mitte = '<div><p class="block-t">Du siehst das, du tust das</p><div class="sehen">%s</div></div>' % sehen
    alias = ' <span class="alias">%s</span>' % b["alias"] if b.get("alias") else ""
    heute = ' <span class="heute-pill">heute</span>' if bid in HEUTE else ""
    return """
  <article class="boss" id="{id}">
    <header>
      <span class="nr">{nr}</span><h3>{name}{alias}</h3><span class="ort">{ort}</span>
      <span class="stufe" style="--sf:{farbe}">{stufe}</span>{heute}
      <span class="videos"><a href="{v2}" target="_blank" rel="noopener">Guide ab {z2}</a><a href="{v1}" target="_blank" rel="noopener">Durchlauf ab {z1}</a></span>
    </header>
    <div class="inhalt">
      <p class="kurz">{kurz}</p>
      {kopf}
      {extra}
      {mitte}
      <div><p class="block-t">Dein Job</p>{rollen}</div>
      {klassen}
      <details class="mehr"><summary>Ablauf im Detail und was noch offen ist</summary>{detail}</details>
    </div>
  </article>""".format(id=bid, nr=nr, name=b["name"], alias=alias, ort=b["ort"], farbe=st_farbe, stufe=st_name,
                       heute=heute, v2=VIDEO2 % b["t2"], z2=mmss(b["t2"]), v1=VIDEO % b["t"], z1=mmss(b["t"]),
                       kurz=b["kurz"], kopf=kopf, extra=extra, mitte=mitte, rollen=rollen_block(b),
                       klassen=klassen_block(b), detail=b["detail"])


def mmss(sek):
    return "%02d:%02d" % (sek // 60, sek % 60)


def bosse_block():
    teile = []
    nr = 0
    for gid, titel, text, ids in GRUPPEN:
        teile.append('<h2 class="gruppe" id="g-%s">%s</h2><p class="unter">%s</p>' % (gid, titel, text))
        for bid in ids:
            nr += 1
            teile.append(boss_karte(bid, nr))
    return "\n".join(teile)


def klassen_karten():
    sonder = {key: [] for key, _, _ in KLASSEN}
    for bid in REIHENFOLGE:
        b = BOSSE[bid]
        for key, text in b["klassen"].items():
            sonder[key].append("<li><b>%s:</b> %s</li>" % (b["name"], text))
    teile = []
    for key, name, farbe in KLASSEN:
        p = KLASSEN_PREP[key]
        mit = "".join("<li><b>%s:</b> %s</li>" % (a, t) for a, t in p["mit"])
        kann = "".join("<li>%s</li>" % t for t in p["kann"])
        teile.append("""
    <details class="kkarte" data-k="{key}" style="--kc:{farbe}">
      <summary><b>{name}</b><span>{rollen}</span></summary>
      <div class="innen">
        <div><h4>Das bringst du mit</h4><ul>{mit}</ul></div>
        <div><h4>Das kannst nur du</h4><ul>{kann}</ul></div>
        <div style="grid-column:1/-1"><h4>Deine Aufgabe je Boss</h4><ul>{sonder}</ul></div>
      </div>
    </details>""".format(key=key, farbe=farbe, name=name, rollen=p["rollen"], mit=mit, kann=kann, sonder="".join(sonder[key])))
    return "\n".join(teile)


KILL_GRUPPEN = [(None, ["bandalar"]), ("Norden · The Undergrove", ["gloomlurker", "gharalis", "kathris"]),
                ("Osten · Verdant Labyrinth", ["decay", "battalion", "sylvestris"]),
                ("Süden · Southern Peaks", ["anara", "minderel", "stillwind"]),
                ("Schluss · The Rootspire", ["council", "nythus", "wildking"])]
KURZNAME = {"bandalar": "Bandalar", "gloomlurker": "Gloomlurker", "gharalis": "Gharalis", "kathris": "Kathris",
            "decay": "Ancient of Decay", "battalion": "Battalion", "sylvestris": "Sylvestris", "anara": "Anara",
            "minderel": "Minderel", "stillwind": "Stillwind", "council": "Council", "nythus": "Nythus",
            "wildking": "The Wild King"}


def kills_block():
    zeilen = []
    for gruppe, ids in KILL_GRUPPEN:
        if gruppe:
            zeilen.append('<div class="kgruppe">%s</div>' % gruppe)
        for bid in ids:
            breite = ("%.1f" % (KILLS[bid] * 100.0 / KILLS["bandalar"])).rstrip("0").rstrip(".")
            zeilen.append('<div class="kz"><span>%s</span><i style="--w:%s%%;--f:%s"></i><b>%s</b></div>'
                          % (KURZNAME[bid], breite, STUFEN[stufe(bid)][1], "{:,}".format(KILLS[bid]).replace(",", ".")))
    return "\n".join(zeilen)


ROUTE_TEXT = {
    "gharalis": "Norden. Erst drei Perlen holen.", "kathris": "Norden. Der Prüfstein des Flügels.",
    "battalion": "Osten. Drei Bosse im Wechsel.", "anara": "Süden. Seit Donnerstag abgeschwächt.",
    "sylvestris": "Osten. Vor allem ein Heiltest.", "minderel": "Süden. Erst heilen, dann kämpfen.",
    "stillwind": "Süden. Nicht von der Plattform fallen.",
}


def route_block():
    zeilen = []
    for i, bid in enumerate(HEUTE + DANACH, 1):
        b = BOSSE[bid]
        s_name, s_farbe = STUFEN[stufe(bid)]
        klasse = "heute" if bid in HEUTE else "danach"
        alias = " (%s)" % b["alias"] if b.get("alias") else ""
        zeilen.append('<li class="%s"><i>%d</i><div><a href="#%s"><b>%s%s</b></a><span>%s</span></div>'
                      '<em style="--sf:%s">%s</em></li>' % (klasse, i, bid, b["name"], alias, ROUTE_TEXT[bid], s_farbe, s_name))
        if i == len(HEUTE):
            zeilen.append('<li class="trenner">danach, wenn Zeit bleibt</li>')
    return "".join(zeilen)


def nav():
    teile = []
    for gid, titel, _, ids in GRUPPEN:
        if gid == "heute":
            for bid in ids:
                teile.append('<a class="haupt" href="#%s">%s</a>' % (bid, KURZNAME[bid]))
        else:
            teile.append('<a href="#g-%s">%s</a>' % (gid, {"danach": "Danach", "offen": "Nicht im Plan", "schluss": "Schluss"}[gid]))
    return "".join(teile)


def seite():
    rollen_knoepfe = "".join('<button type="button" data-rolle="%s" aria-pressed="false" style="--c:%s"><i></i>%s</button>'
                             % (k, f, n) for k, n, f in ROLLEN)
    klassen_knoepfe = "".join('<button type="button" data-klasse="%s" aria-pressed="false" style="--c:%s"><i></i>%s</button>'
                              % (k, f, n) for k, n, f in KLASSEN)
    regeln = "".join("<li>%s<b>%s</b><span>%s</span></li>" % (ic(i), t, x) for i, t, x in REGELN)
    check = "".join("<li>%s</li>" % c for c in CHECK)
    return SEITE.format(
        v=VERSION, defs=lies(HIER, "bilder", "_defs.html"), weg=bild("weg"), route=route_block(), kills=kills_block(),
        kstand=KILLS_STAND, rollen=rollen_knoepfe, klassen=klassen_knoepfe, nav=nav(), check=check, regeln=regeln,
        bosse=bosse_block(), kkarten=klassen_karten(), forever=lies(HIER, "schurke.html"))


SEITE = """<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Hyjal Summit: Raid-Prep 20er</title>
<meta name="description" content="Taktik für Hyjal Summit in WoW Forever: Route für heute, alle 13 Bosse, Aufgaben je Rolle und Klasse.">
<meta name="robots" content="noindex">
<link rel="stylesheet" href="style.css?v={v}">
</head>
<body>
{defs}
<header class="kopf">
  <div class="wrap">
    <div class="ober">WoW Forever · 20er Raid · Stand 13.12.2026 · Version 3</div>
    <h1>Hyjal Summit</h1>
    <p>Raid-Prep für heute Abend. Oben die Route, dann je Boss drei Merksätze, ein bewegtes Bild und dein Job. Alle 13 Bosse, mit dem Progress-Guide vom 12.12. und den Hotfixes seit Donnerstag.</p>
    <p style="margin-top:10px"><a href="barrow.html">Zum 10er: Barrow Deeps, Spickzettel für Nahkämpfer</a></p>
  </div>
</header>

<main class="wrap">

<section id="route" style="padding-top:14px">
  <h2>Heute Abend: wohin?</h2>
  <p class="unter">Bandalar ist Pflicht, danach stehen drei Flügel offen. Vom Eingang aus liegt das Verdant Labyrinth in der Mitte und die Southern Peaks rechts. Die Farbe zeigt, wie viele Gilden den Boss schon gelegt haben: je grüner, desto machbarer.</p>
  <div class="wegraster">
    {weg}
    <div>
      <p class="block-t">Plan des Raidleads</p>
      <ol class="route">{route}</ol>
      <ul class="farben">
        <li><i style="background:#5fd39a"></i>leicht: mindestens 4 von 10 Gilden</li>
        <li><i style="background:#f0c060"></i>mittel: 1 bis 4 von 10</li>
        <li><i style="background:#ff9a4c"></i>schwer: weniger als 1 von 10</li>
        <li><i style="background:#ff6b5e"></i>sehr schwer: weniger als 2 von 100</li>
      </ul>
      <details class="mehr" style="margin-top:12px"><summary>Die Zahlen dahinter</summary>
        <div class="kills" style="margin-top:10px">
          <p>Gilden mit Kill je Boss, Stand {kstand}. Anteile gerechnet auf die Gilden mit Bandalar-Kill. Spätere Bosse eines Flügels haben auch deshalb weniger Kills, weil man erst an den früheren vorbei muss.</p>
          {kills}
        </div>
      </details>
    </div>
  </div>
</section>

<section id="wahl" style="padding-top:0">
  <div class="wahl">
    <h2>Was spielst du?</h2>
    <p>Tipp deine Rolle und deine Klasse an. Dann zeigt jede Bosskarte nur noch deinen Job, größer geschrieben, plus den Tipp für deine Klasse. Die Wahl bleibt gespeichert.</p>
    <div class="reihe"><span>Rolle</span>{rollen}</div>
    <div class="reihe"><span>Klasse</span>{klassen}</div>
  </div>
</section>

</main>

<nav class="leiste" aria-label="Bosse">
  <div class="wrap">
    <div class="chips"><a href="#route">Route</a><a href="#vorher">Vorher</a>{nav}<a href="#klassen">Klassen</a></div>
    <div class="du"><span id="du-text">Du siehst: <b>alle Rollen</b></span><a href="#wahl">ändern</a></div>
  </div>
</nav>

<main class="wrap">

<section id="vorher">
  <h2>Vor dem ersten Pull</h2>
  <p class="unter">Was der Raid klärt, bevor jemand den ersten Boss anfasst.</p>
  <ul class="check">{check}</ul>
</section>

<section id="regeln">
  <h2>Fünf Regeln für jeden Boss</h2>
  <p class="unter">Diese Muster kommen im ganzen Raid wieder.</p>
  <ul class="regeln">{regeln}</ul>
  <ul class="legende" aria-label="Zeichen in den Schaubildern">
    <li><i style="background:var(--boss)"></i>Boss</li>
    <li><i style="background:var(--tank)"></i>T Tank</li>
    <li><i style="background:var(--heil)"></i>H Heiler</li>
    <li><i style="background:var(--nah)"></i>N Nahkampf</li>
    <li><i style="background:var(--nah);box-shadow:0 0 0 2px var(--gold)"></i>S Schurke</li>
    <li><i style="background:var(--fern)"></i>F Fernkampf</li>
    <li><i style="background:var(--add)"></i>Add</li>
  </ul>
</section>

<section id="bosse">
{bosse}
</section>

<section id="klassen">
  <h2>Raid-Prep je Klasse</h2>
  <p class="unter">Was du mitbringst, was nur deine Klasse kann und was du bei welchem Boss tust. Zahlen aus der Forever-Datenbank von Wowhead, Empfehlungen aus den Klassen-Guides von Method, Conquest Capped und Icy Veins. Die Aufgaben je Boss sind aus den Mechaniken abgeleitet. In Forever gibt es Paladin und Schamane auf beiden Fraktionen.</p>
  <div class="klassen">
{kkarten}
  </div>
</section>

{forever}

</main>

<footer>
  <div class="wrap">
    <p><b>Woher das stammt</b></p>
    <ul>
      <li>Progress-Guide: "Hyjal Summit COMPLETE Raid Guide - WoW Forever" von Jampanos, hochgeladen am 12.12.2026: <a href="https://www.youtube.com/watch?v=de8iFcsMWbM" target="_blank" rel="noopener">youtube.com/watch?v=de8iFcsMWbM</a>. Die Links "Guide ab" führen dorthin.</li>
      <li>Durchlauf: "Hyjal Summit Raid Guide and Walkthrough | WoW Forever" von Shindigg (Gilde Progress), hochgeladen am 10.12.2026: <a href="https://www.youtube.com/watch?v=itCVJvogAM0" target="_blank" rel="noopener">youtube.com/watch?v=itCVJvogAM0</a>. Die Links "Durchlauf ab" führen dorthin. Die Bossbilder sind Standbilder aus beiden Videos.</li>
      <li>Boss-Guides auf Basis von Kill-Videos und Logs: <a href="https://forg.gg/en/forever/raids/hyjal-summit" target="_blank" rel="noopener">forg.gg</a>, <a href="https://umbralmarket.com/forever/guides/hyjal-summit" target="_blank" rel="noopener">umbralmarket.com</a>, <a href="https://classicwowforever.com/boss-guides/bandalar/" target="_blank" rel="noopener">classicwowforever.com</a>, <a href="https://mobalytics.gg/wow-forever/hyjal-summit-raid" target="_blank" rel="noopener">mobalytics.gg</a> (nur über Suchergebnisse gelesen), <a href="https://www.warcrafttavern.com/forever/guides/hyjal-summit/" target="_blank" rel="noopener">warcrafttavern.com</a>.</li>
      <li>Hotfixes: <a href="https://us.forums.blizzard.com/en/wow/t/wow-forever-raid-adjustments-%E2%80%93-december-10/2446356" target="_blank" rel="noopener">Blizzard-Forum, Raid-Anpassungen vom 10.12.2026</a>, <a href="https://news.blizzard.com/en-us/article/24315281/wow-forever-hotfixes-december-11-2026" target="_blank" rel="noopener">Blizzard-Hotfixes vom 11.12.2026</a>, <a href="https://news.blizzard.com/en-us/article/24315281/wow-forever-hotfixes-november-23-2026" target="_blank" rel="noopener">Weltbuffs: Hotfix vom 23.11.2026</a>.</li>
      <li>Kill-Zahlen: <a href="https://wowforeverprogress.com/en/raids/hyjal-summit" target="_blank" rel="noopener">wowforeverprogress.com</a>, Stand {kstand}. Klassen: Wowhead-Datenbank für Forever, <a href="https://www.method.gg/wow-forever/list-of-all-consumables-and-enchants-in-wow-forever" target="_blank" rel="noopener">Method</a>, <a href="https://conquestcapped.com/guides/wow-forever/raid-consumables/" target="_blank" rel="noopener">Conquest Capped</a>, Icy Veins, foreverchanges.pro.</li>
    </ul>
    <p>Zahlen und Zeiten stammen aus den ersten Kills und können sich mit Hotfixes ändern. Wo Quellen sich widersprechen oder nur eine etwas sagt, steht es bei jedem Boss unter "Ablauf im Detail". <a href="v1.html">Zur ersten Fassung</a>.</p>
  </div>
</footer>
<script src="app.js?v={v}"></script>
</body>
</html>
"""


ZUSATZ_CSS = """
/* Route */
.route{list-style:none;margin:0;padding:0;display:grid;gap:6px}
.route li{display:grid;grid-template-columns:30px 1fr auto;gap:10px;align-items:center;background:var(--karte);border:1px solid var(--linie);border-radius:10px;padding:7px 10px}
.route li.heute{border-color:var(--gold);background:linear-gradient(90deg,rgba(240,192,96,.12),var(--karte))}
.route li.danach{opacity:.85}
.route li.trenner{display:block;background:none;border:0;padding:4px 2px 0;color:var(--leise);font-size:12px;letter-spacing:.1em;text-transform:uppercase}
.route li i{font-style:normal;font-weight:800;width:26px;height:26px;border-radius:50%;background:#fff;color:#08110e;display:grid;place-items:center;font-size:13px}
.route li a{color:inherit;text-decoration:none}
.route li b{display:block;line-height:1.2}
.route li span{color:var(--leise);font-size:13px}
.route li em,.stufe{font-style:normal;font-size:12px;font-weight:800;border-radius:999px;padding:2px 10px;color:#08110e;background:var(--sf);white-space:nowrap}
.heute-pill{font-size:12px;font-weight:800;border-radius:999px;padding:2px 10px;color:#221a05;background:var(--gold);white-space:nowrap}
.alias{font-family:system-ui,sans-serif;font-size:15px;font-weight:600;color:var(--gold);white-space:nowrap}
.boss .videos{margin-left:auto;display:flex;gap:12px;flex-wrap:wrap;font-size:14px;font-weight:600}
@media(max-width:520px){.boss .videos{margin-left:0}}
h2.gruppe{font-size:26px;margin:34px 0 4px;padding-top:12px;border-top:2px solid var(--gold);color:var(--gold)}
.farben{list-style:none;margin:10px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:4px 14px;font-size:13px;color:var(--leise)}
.farben i{display:inline-block;width:12px;height:12px;border-radius:50%;margin-right:5px;vertical-align:-1px}
@media(min-width:860px){.merk.drei{grid-template-columns:repeat(3,minmax(0,1fr))}.merk.drei li{grid-template-columns:1fr;align-content:start;justify-items:start}.merk.drei .ic{justify-self:start}}
/* Foto */
.foto{margin:0;border-radius:12px;overflow:hidden;border:1px solid var(--linie);background:#000}
.foto img{display:block;width:100%;height:auto;aspect-ratio:2/1;object-fit:cover;object-position:center 72%}
.foto figcaption{font-size:12.5px;color:var(--leise);padding:6px 10px;background:var(--bg2)}
"""


def css():
    teile = [lies(HIER, "basis.css"), lies(HIER, "anim.css"), lies(HIER, "anim-neu.css")]
    for name in ("anim-1312.css",):
        if os.path.exists(os.path.join(HIER, name)):
            teile.append(lies(HIER, name))
    teile.append(ZUSATZ_CSS)
    for key, _, _ in KLASSEN:
        teile.append('body[data-klasse="%s"] .ktipp p[data-k="%s"]{display:block}' % (key, key))
    return "\n".join(teile)


def main():
    ziel = sys.argv[1]
    with open(ziel, "w", encoding="utf-8", newline="\n") as f:
        f.write(seite())
    with open(os.path.join(os.path.dirname(os.path.abspath(ziel)), "style.css"), "w", encoding="utf-8", newline="\n") as f:
        f.write(css())
    print("geschrieben:", ziel)


if __name__ == "__main__":
    main()
