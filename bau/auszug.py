"""Einmalig: zieht die Schaubilder (figure) je Boss und das Animations-CSS aus der Version 1 heraus."""
import os
import re
import sys

quelle = sys.argv[1]
ziel = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bilder")
os.makedirs(ziel, exist_ok=True)

with open(quelle, encoding="utf-8") as f:
    text = f.read()

for boss in ("bandalar", "gloomlurker", "gharalis", "kathris", "decay", "anara"):
    a = text.find('<article class="boss" id="%s">' % boss)
    if a < 0:
        print("fehlt:", boss)
        continue
    fa = text.find("<figure", a)
    fe = text.find("</figure>", fa) + len("</figure>")
    with open(os.path.join(ziel, boss + ".html"), "w", encoding="utf-8", newline="\n") as aus:
        aus.write(text[fa:fe] + "\n")
    print(boss, fe - fa)

bloecke = re.findall(r"<style>(.*?)</style>", text, flags=re.S)
with open(os.path.join(os.path.dirname(ziel), "anim.css"), "w", encoding="utf-8", newline="\n") as aus:
    aus.write(bloecke[1].strip() + "\n")
print("anim.css", len(bloecke[1]))

defs = re.search(r'<svg width="0" height="0".*?</svg>', text, flags=re.S).group(0)
with open(os.path.join(ziel, "_defs.html"), "w", encoding="utf-8", newline="\n") as aus:
    aus.write(defs + "\n")
print("defs", len(defs))
