"""Setzt die ausführlichen Karten der letzten vier Bosse in barrow.html ein.

Aufruf: py -3 -I -X utf8 bau/barrow_letzte4.py
Geht von der letzten eingecheckten Fassung vor dem Umbau aus (git show d0d9b3a:barrow.html) und ist wiederholbar.
"""
import os
import re
import subprocess

HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.dirname(HIER)


def lies(name):
    with open(os.path.join(HIER, name), encoding="utf-8") as f:
        return f.read()


html = subprocess.run(["git", "-C", WURZEL, "show", "d0d9b3a:barrow.html"], capture_output=True, check=True).stdout.decode("utf-8")
html = html.replace("\r\n", "\n")


def tausch(alt, neu):
    global html
    assert html.count(alt) == 1, (html.count(alt), alt[:80])
    html = html.replace(alt, neu)


CSS = """.merk.eng li{grid-template-columns:minmax(0,1fr)}
.jobs.erst{grid-template-columns:minmax(0,1fr)}.jobs.erst .job{border-color:var(--rc);box-shadow:0 0 0 1px var(--rc) inset}
.tuer{margin:0 0 4px}
.schritte{min-height:84px}
.geh3{animation:geh3 var(--dur,12s) infinite ease-in-out}
@keyframes geh3{0%,68%{transform:translate(0,0)}80%,97%{transform:translate(var(--dx),var(--dy))}100%{transform:translate(0,0)}}
.bombe{animation:bombe var(--dur,12s) infinite ease-in-out}
@keyframes bombe{0%,36%{transform:translate(0,0)}46%,54%{transform:translate(var(--dx),var(--dy))}64%,100%{transform:translate(0,0)}}
.kugel{animation:kugel var(--dur,12s) infinite linear}
@keyframes kugel{0%,8%{transform:translate(0,0)}28%,100%{transform:translate(134px,0)}}
.lauf{animation:lauf var(--dur,12s) infinite ease-in-out}
@keyframes lauf{0%,42%{transform:translate(0,0)}48%,54%{transform:translate(18px,-84px)}60%,100%{transform:translate(98px,-112px)}}
@media (prefers-reduced-motion:reduce){.bild svg .s2,.bild svg .s3{display:none}}
</style>"""
tausch("</style>", CSS)
tausch("was Nahkämpfer bei den fünf offenen Bossen beachten müssen.", "alle acht Bosse, die letzten vier ausführlich.")
tausch("<title>Barrow Deeps: Spickzettel für Nahkämpfer (10er)</title>", "<title>Barrow Deeps: alle 8 Bosse (10er)</title>")
tausch("Stand 15.12.2026</div>", "Stand 18.12.2026</div>")
tausch("<p>Spickzettel für Nahkämpfer. Fünf Bosse sind offen, die Reihenfolge ist frei. Die drei Bosse im Gefängnis brauchen die Brosche der Watchers, dafür gibt es noch keine belegte Taktik.</p>",
       "<p>Die letzten vier Bosse ausführlich mit Schaubild, die ersten vier als Kurzfassung. Geschrieben für Nahkämpfer, mit den Aufgaben der anderen Rollen darunter.</p>")

nav = re.search(r'<div class="chips">.*?</div>', html, re.S).group()
tausch(nav, '<div class="chips"><a class="haupt" href="#blick">Kurzfassung</a><a class="haupt" href="#well">Well</a>'
            '<a class="haupt" href="#dellynar">Del\'lynar</a><a class="haupt" href="#ravus">Ravus + Darlissa</a>'
            '<a class="haupt" href="#sonya">Sonya</a><a href="#vorher">Vorher</a><a href="#chillhowl">Chillhowl</a>'
            '<a href="#tangleclaw">Tangleclaw</a><a href="#khalith">Khalith</a><a href="#amethrax">Amethrax</a></div>')

blick = re.search(r'<section id="blick">.*?</section>', html, re.S).group()
BLICK = """<section id="blick">
  <h2>Kurzfassung der letzten vier</h2>
  <p class="unter">Zum Überfliegen kurz vor dem Pull. Tipp auf den Namen für die ganze Taktik.</p>
  <ul class="blick">
    <li><a href="#well">Well of Sorrow<small>5 Minuten Zeit</small></a><span class="tod"><b>Gefahr:</b> Niemand steht im Nahkampf, dann stirbt der ganze Raid.</span><span class="tu"><b>Du:</b> Am Boss bleiben, 8 Meter Abstand mit Buff, bei etwa 18 Stapeln in eine Pfütze.</span></li>
    <li><a href="#dellynar">Del'lynar Songwood<small>der leichteste im Gefängnis</small></a><span class="tod"><b>Gefahr:</b> Niemand fängt die Kugel ab.</span><span class="tu"><b>Du:</b> Nur bei deiner Gruppe in die Flugbahn. Nach jeder zweiten Kugel an die Wand gegenüber.</span></li>
    <li><a href="#ravus">Ravus und Darlissa<small>ein gemeinsamer Lebensbalken</small></a><span class="tod"><b>Gefahr:</b> Verzauberte kommen dem Boss näher als 15 Meter.</span><span class="tu"><b>Du:</b> Verzauberte betäuben. Bombe sofort an den Rand tragen.</span></li>
    <li><a href="#sonya">Sonya Darkhallow<small>der schwerste</small></a><span class="tod"><b>Gefahr:</b> Der Avatar lebt länger als eine Minute.</span><span class="tu"><b>Du:</b> Im Dunkeln mit der Gruppe weiterlaufen. Alle Cooldowns für den Avatar aufheben.</span></li>
  </ul>
</section>"""
tausch(blick, BLICK)

# Well wandert in den neuen Abschnitt, Amethrax wird Nummer 4
html, n = re.subn(r'  <article class="boss" id="well">.*?</article>\n\n', "", html, count=1, flags=re.S)
assert n == 1
tausch('<span class="nr">5</span><h3>Amethrax</h3>', '<span class="nr">4</span><h3>Amethrax</h3>')
tausch("<h2>Die fünf Bosse</h2>", "<h2>Die ersten vier, kurz</h2>")

vorher = re.search(r'<section id="vorher">.*?</section>', html, re.S).group()
VORHER = """<section id="vorher">
  <h2>Vorher einpacken</h2>
  <ul class="check">
    <li><b>Große Schattenschutztränke</b> für Sonya, Ravus und Darlissa. Fast ihr ganzer Schaden ist Schatten.</li>
    <li><b>Große Frostschutztränke</b> für Well of Sorrow und Chillhowl.</li>
    <li><b>Arkanschutz</b> für Del'lynar, falls vorhanden: Alle seine Zauber sind Arkan.</li>
    <li><b>Verkrüppelndes Gift (Crippling Poison)</b> für verzauberte Mitspieler und für Khalith.</li>
    <li><b>Goblin-Sprengladungen (Sapper Charges)</b> für den Avatar bei Sonya, wenn du Ingenieur bist.</li>
    <li><b>Große Naturschutztränke</b> für Khalith und Arrax.</li>
    <li><b>Weltbuffs:</b> Sie fallen beim Betreten des Raids ab.</li>
  </ul>
</section>"""
tausch(vorher, "")
tausch('<section id="bosse">', lies("barrow-letzte4.html") + "\n" + VORHER + '\n\n<section id="bosse">')
tausch("<body>\n", "<body>\n" + lies(os.path.join("bilder", "_defs.html")) + "\n")

tausch("    <ul>\n      <li>Guides, gelesen am 15.12.2026:", """    <ul>
      <li>Die letzten vier, gelesen am 18.12.2026: Method (<a href="https://www.method.gg/wow-forever/raids/the-barrow-deeps/well-of-sorrow" target="_blank" rel="noopener">Well</a>, <a href="https://www.method.gg/wow-forever/raids/the-barrow-deeps/dellynar-songwood" target="_blank" rel="noopener">Del'lynar</a>, <a href="https://www.method.gg/wow-forever/raids/the-barrow-deeps/sonya-darkhallow" target="_blank" rel="noopener">Sonya</a>), Umbral Market mit Logs (<a href="https://umbralmarket.com/forever/guides/barrow-deeps/dellynar-songwood" target="_blank" rel="noopener">Del'lynar</a>, <a href="https://umbralmarket.com/forever/guides/barrow-deeps/ravus-and-darlissa" target="_blank" rel="noopener">Ravus und Darlissa</a>, <a href="https://umbralmarket.com/forever/guides/barrow-deeps/sonya-darkhallow" target="_blank" rel="noopener">Sonya</a>), <a href="https://kami-labs.fr/en/wow-forever/derniers-boss-des-profondeurs-des-saisons-wow-forever/" target="_blank" rel="noopener">Kami Labs</a>.</li>
      <li>Hotfixes vom 16.12.2026: <a href="https://news.blizzard.com/en-us/article/24315281/wow-forever-hotfixes-december-16-2026" target="_blank" rel="noopener">Blizzard</a>, Werte je Boss über <a href="https://wowhandbook.com/raids/barrow-deeps/" target="_blank" rel="noopener">wowhandbook.com</a>.</li>
      <li>Die ersten vier, gelesen am 15.12.2026:""")
tausch("Wipe-Zahlen und Zeiten am Well:", "Zeiten am Well:")

with open(os.path.join(WURZEL, "barrow.html"), "w", encoding="utf-8", newline="\n") as f:
    f.write(html)
print("ok", len(html), "Bosskarten:", html.count('<article class="boss"'))
