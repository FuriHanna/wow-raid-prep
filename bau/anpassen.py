"""Einmalig: passt die aus Version 1 gezogenen Schaubilder an die Standbilder des Videos an (Farben, Formen)."""
import os
import sys

ordner = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bilder")

AENDERUNGEN = [
    ("bandalar.html",
     '<ellipse cx="180" cy="125" rx="165" ry="112" fill="#24382d" stroke="#3b5a49" stroke-width="2"/>',
     '<circle cx="180" cy="132" r="106" fill="#5d5040" stroke="#3fb5a3" stroke-width="4"/><circle cx="180" cy="132" r="92" fill="none" stroke="#3fb5a3" stroke-width="1" opacity=".5"/>'),
    ("gloomlurker.html",
     '<rect class="g-nebel" width="360" height="230" fill="#050b09" mask="url(#nebel)"/>',
     '<rect class="g-nebel" width="360" height="230" fill="#8f8b7a" mask="url(#nebel)"/>'),
    ("gloomlurker.html",
     '<text class="lbl g-nebel" x="70" y="222">Sicht: knapp 30 Meter</text>',
     '<text class="lblh g-nebel" x="70" y="222" style="fill:#10181a">Sicht: knapp 30 Meter</text>'),
    ("gloomlurker.html",
     '<text class="lblh" x="304" y="42" text-anchor="middle">Horror</text>',
     '<text class="lblh" x="304" y="42" text-anchor="middle" style="fill:#10181a">Horror</text>'),
    ("gharalis.html",
     '<circle cx="180" cy="120" r="104" fill="#2b3a36" stroke="#4a6158" stroke-width="2"/>',
     '<polygon points="137,16 223,16 284,77 284,163 223,224 137,224 76,163 76,77" fill="#34423d" stroke="#5a7168" stroke-width="2"/><circle cx="180" cy="120" r="82" fill="#3d4d47" stroke="#5a7168" stroke-width="1.5"/>'),
    ("decay.html", 'fill="#8a6a3a" stroke="#4d3a1c"', 'fill="#8f3a36" stroke="#4a1a1a"'),
    ("decay.html", "braun: Pilzfeld, nicht betreten", "rotbraun: Pilzfeld, nicht betreten"),
    ("decay.html", "Pilzfeldern\">", "Pilzfeldern\">"),
    ("anara.html",
     '<circle cx="180" cy="122" r="108" fill="#22344f" stroke="#4a6a94" stroke-width="2"/>',
     '<circle cx="180" cy="122" r="108" fill="#6a5b40" stroke="#c9a34a" stroke-width="3"/>'),
    ("anara.html",
     '<circle cx="180" cy="122" r="52" fill="none" stroke="#9db3a8" stroke-dasharray="3 6" opacity=".6"/>',
     '<circle cx="180" cy="122" r="52" fill="#a9c6d8" fill-opacity=".28" stroke="#d6e9f5" stroke-width="1.5" opacity=".9"/>'),
    ("anara.html", '<g class="a-fall" fill="#ffe36b">', '<g class="a-fall" fill="#e6f5ff" stroke="#7fc4ff" stroke-width="1">'),
    ("anara.html", '<rect width="360" height="240" fill="#16243a"/>', '<rect width="360" height="240" fill="#2a2418"/>'),
    ("anara.html", '<text class="lbl" x="18" y="22">Laufrichtung</text>', '<text class="lblh" x="18" y="22">Laufrichtung</text>'),
]

fehler = 0
for datei, alt, neu in AENDERUNGEN:
    pfad = os.path.join(ordner, datei)
    with open(pfad, encoding="utf-8") as f:
        text = f.read()
    n = text.count(alt)
    if n == 0:
        if neu in text:
            print("schon da:", datei, alt[:50])
            continue
        print("NICHT GEFUNDEN:", datei, alt[:70])
        fehler += 1
        continue
    text = text.replace(alt, neu)
    with open(pfad, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("ok (%d):" % n, datei, alt[:50])
sys.exit(1 if fehler else 0)
