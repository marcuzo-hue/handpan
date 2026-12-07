#!/usr/bin/env python3
"""Genererar src/d-aegean-20.html från skaldata (ackord, följder). Kör före build.py."""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
js = (ROOT / "assets/js/scales.js").read_text()
line = [l for l in js.splitlines() if "'d-aegean-20'" in l][0]
BOTTOM = re.search(r"bottom: (\[[^\]]*\])", line).group(1).replace("'", '"')
BOTTOM = set(json.loads(BOTTOM))
CH = json.loads(re.search(r"chords: (\{.*?\}) \},", line).group(1))
ALL = set(json.loads(re.search(r"map: (\{.*?\}), chords", line).group(1)))
def pr(n): return n.replace("b", "♭") if re.match(r"^[A-G]b\d$", n) else n
def side(notes):
    o = [pr(n) for n in notes if n not in BOTTOM]; u = [pr(n) for n in notes if n in BOTTOM]
    s = []
    if o: s.append(" + ".join(o) + " <span class=\"u-tag\">ovansidan</span>")
    if u: s.append(" + ".join(u) + " <span class=\"u-tag\">undersidan</span>")
    return " · ".join(s)

INFO = {
 'D':('D F# A','Hemma. Grundackordet, ljust och stabilt.'),
 'Dmaj7':('D F# A C#','Drömskt och mjukt, själva "Aegean-klangen".'),
 'Dmaj7#11':('D F# A C# G#','Det mest lydiska ackordet: svävande, filmiskt.'),
 'Dadd9':('D F# A E','Öppet och luftigt.'),
 'E':('E G# B','Lyfter och vill framåt. Typiskt lydiskt mot D.'),
 'E7':('E G# B D','Spänning som vill lösas upp till A.'),
 'E/D':('D + E G# B','E-dur över D i basen, den klassiska lydiska färgen.'),
 'F#m':('F# A C#','Vemodigt och varmt.'),
 'F#m7':('F# A C# E','Mjukt vemod, jazzigt.'),
 'A':('A C# E','Glatt och öppet.'),
 'Amaj7':('A C# E G#','Ljust, romantiskt.'),
 'Bm':('B D F#','Melankoliskt, djupt med B2 i botten.'),
 'Bm7':('B D F# A','Varmt och längtande.'),
 'C#m':('C# E G#','Mystiskt och högt.'),
 'C#m7':('C# E G# B','Glittrande och sorgset.'),
 'G#ø (m7♭5)':('G# B D F#','Ovanligt och spänt, för filmmusikkänsla.'),
}
rows = "\n".join(
  f'<tr><td><button class="play-btn" type="button" data-play="{" ".join(v)}" aria-label="Spela {k}">▶</button></td><td><strong>{k}</strong></td><td>{INFO[k][0]}</td><td>{side(v)}</td><td>{INFO[k][1]}</td></tr>'
  for k, v in CH.items())

PROGS = [
 ("Den drömska lydiska följden", "Dmaj7 – E – F#m7 – E", "Kärnan i skalan. Växlingen mellan Dmaj7 och E är det som får det att sväva.",
  [("Dmaj7",["D3","F#3","A3","C#4"]),("E",["E3","B3","G#4"]),("F#m7",["F#3","A3","C#4","E4"]),("E",["E3","G#3","B3"])]),
 ("Den varma, melankoliska följden", "Bm7 – A – Dmaj7 – E", "Börjar djupt med B2 och landar i ljus.",
  [("Bm7",["B2","D3","F#3","A3"]),("A",["A3","C#4","E4"]),("Dmaj7",["D3","F#3","A3","C#4"]),("E",["E3","B3","G#4"])]),
 ("Den svävande följden", "F#m – D – A – E", "Samma ackord som många stora poplåtar, men med lydisk start.",
  [("F#m",["F#3","A3","C#4"]),("D",["D3","F#3","A3"]),("A",["A3","C#4","E4"]),("E",["E3","B3","G#4"])]),
 ("Lydisk vaggvisa", "D – E/D – D – E/D", "Dingen ligger kvar i basen medan E-dur glider ovanpå. Spela långsamt.",
  [("D",["D3","F#3","A3"]),("E/D",["D3","E3","G#3","B3"]),("D",["D3","F#3","A3","D4"]),("E/D",["D3","E4","G#4","B4"])]),
 ("Filmmusik", "Dmaj7#11 – Bm7 – F#m7 – E", "Stor, öppen och filmisk. Låt varje ackord klinga ut helt.",
  [("Dmaj7#11",["D3","F#3","A3","C#4","G#4"]),("Bm7",["B2","D3","F#3","A3"]),("F#m7",["F#3","A3","C#4","E4"]),("E",["E3","G#3","B3","E4"])]),
 ("Popföljden", "A – E – F#m – D", "Världens vanligaste ackordföljd. Allt du spelar ovanpå låter som en låt.",
  [("A",["A3","C#4","E4"]),("E",["E3","G#3","B3"]),("F#m",["F#3","A3","C#4"]),("D",["D3","F#3","A3"])]),
 ("Jazzig ljus", "Amaj7 – Dmaj7 – C#m7 – F#m7", "Mjuka sjundeackord. Spela som långsamma arpeggion.",
  [("Amaj7",["A3","C#4","E4","G#4"]),("Dmaj7",["D3","F#3","A3","C#4"]),("C#m7",["C#4","E4","G#4","B4"]),("F#m7",["F#3","A3","C#4","E4"])]),
 ("Mörk och mystisk", "Bm – C#m – D – E", "Klättrar steg för steg uppåt, bygger spänning.",
  [("Bm",["B2","D3","F#3","B3"]),("C#m",["C#4","E4","G#4"]),("D",["D3","F#3","A3"]),("E",["E3","G#3","B3"])]),
 ("Längtan", "F#m – Bm – E7 – A", "Klassisk kadens i moll som löser upp sig i A-dur.",
  [("F#m",["F#3","A3","C#4"]),("Bm",["B2","D3","F#3"]),("E7",["E3","G#3","B3","D4"]),("A",["A3","C#4","E4","A4"])]),
 ("Ljusets återkomst", "G#ø – C#m – F#m – Dmaj7#11", "Ovanlig och vacker följd som slutar i det mest lydiska ackordet.",
  [("G#ø",["G#3","B3","D4","F#4"]),("C#m",["C#4","E4","G#4"]),("F#m",["F#3","A3","C#4"]),("Dmaj7#11",["D3","F#3","A3","C#4","G#4"])]),
]
for _,_,_,steps in PROGS:
    for _,ns in steps: assert set(ns) <= ALL, ns
progs = "\n".join(
  f'<div class="prog"><h3>{i+1}. {t} ({seq})</h3><p>{d}</p><ol>' +
  "".join(f'<li><strong>{c}:</strong> {side(ns)}</li>' for c, ns in steps) +
  f'</ol><button class="play-btn" type="button" data-play="{" | ".join(" ".join(ns) for _, ns in steps)}">▶ Spela följden</button></div>'
  for i, (t, seq, d, steps) in enumerate(PROGS))

page = f"""---
title: D Aegean 20 – notkarta, ackord och ackordföljder
h1: D Aegean 20: notkarta, ackord och följder
crumb: D Aegean 20
description: Allt för D Aegean 20 (D-lydisk, 20 toner): exakt notkarta med ovan- och undersida, 16 ackord, 10 ackordföljder med drömska lydiska följder, grooves, arpeggion och övningar. Spela allt direkt i webbläsaren.
keywords: D Aegean 20, Aegean handpan, D lydisk handpan, handpan ackord, Dmaj7 handpan, lydiska ackordföljder, handpan bottentoner, handpan notkarta, Ayasa Aegean
scripts: assets/js/scales.js, assets/js/handpan-player.js, assets/js/duett.js
lead: Den här sidan är byggd för en enda skala: D Aegean 20, en utökad D-lydisk handpan med 13 toner på ovansidan och 7 på undersidan. Notkartan visar var varje ton sitter. Tryck på ett ackord för att se och höra det, eller spela en hel följd.
---
<div class="player" data-handpan-player data-scale="d-aegean-20">
 <div class="player-controls" hidden>
  <select class="scale-select" aria-label="Skala"></select>
  <select class="tune-select" aria-label="Referenston"><option value="440">A = 440 Hz</option></select>
 </div>
 <div class="side-bar" role="group" aria-label="Visa sida">
  <button type="button" data-side="" aria-pressed="true">Båda sidor</button>
  <button type="button" data-side="o" aria-pressed="false">Ovansida</button>
  <button type="button" data-side="u" aria-pressed="false">Undersida</button>
 </div>
 <svg class="pan-svg" viewBox="-66 -66 532 532" role="group" aria-label="Notkarta för D Aegean 20"></svg>
 <p class="legend"><i></i>ovansidan <i class="u"></i>undersidan (sitter under kanten)</p>
 <p class="chord-notes" aria-live="polite"></p>
 <div class="chord-bar" role="group" aria-label="Ackord"></div>
 <p class="scale-notes"></p>
</div>

<p class="callout"><strong>Ny här?</strong> Börja med <a href="aegean-kurs.html">kursen för D Aegean 20</a>: elva lektioner från första slaget till egna stycken. <strong>Spela med telefonen bredvid dig:</strong> <a href="ova.html">Övningsläget</a> visar en ackordföljd i taget med numrerad spelordning, hand och sida, tempo och loop. 31 följder från nybörjare till avancerad.</p>

<h2 id="notkarta">Notkartan</h2>
<p>Kartan visar instrumentet ovanifrån. Tonerna <strong>innanför ringen</strong> sitter på ovansidan: Dingen D3 i mitten, sedan F#3 längst ned närmast dig och vidare uppåt i sicksack, med de högsta tonerna (F#5, G#5, A5) som små fält innanför ringen. Tonerna med <strong>streckad kant utanför ringen</strong> sitter på undersidan, ungefär under den plats de visas: B2 längst bort från dig, E3 nere till vänster, G#3 nere till höger och så vidare.</p>
<div class="table-wrap"><table>
<thead><tr><th>Sida</th><th>Toner (låg → hög)</th></tr></thead>
<tbody>
<tr><td>Ovansida (13)</td><td>D3 · F#3 · A3 · C#4 · D4 · F#4 · G#4 · A4 · C#5 · D5 · F#5 · G#5 · A5</td></tr>
<tr><td>Undersida (7)</td><td>B2 · E3 · G#3 · B3 · E4 · B4 · E5</td></tr>
</tbody></table></div>
<p>Alla toner kommer från <strong>D-lydisk</strong> (D E F# G# A B C#), samma toner som A-dur men med D som grundton. Den höjda kvarten <strong>G#</strong> är det som ger den ljusa, svävande känslan. Du kan inte spela "fel" ton: alla 20 passar ihop.</p>
<p class="callout"><strong>Tangentbord:</strong> på dator spelar <kbd>mellanslag</kbd> Dingen, <kbd>1</kbd>–<kbd>9</kbd> och <kbd>q</kbd> <kbd>w</kbd> <kbd>e</kbd> ovansidan och <kbd>r</kbd>–<kbd>p</kbd> undersidan.</p>

<h2 id="ackord">Ackordbibliotek (16 ackord)</h2>
<p>Tryck ▶ för att höra ackordet som arpeggio och se tonerna lysa upp på kartan ovan. Alla ackord är kontrollerade mot de toner som faktiskt finns på instrumentet.</p>
<div class="table-wrap"><table>
<thead><tr><th></th><th>Ackord</th><th>Toner</th><th>Var</th><th>Känsla</th></tr></thead>
<tbody>
{rows}
</tbody></table></div>

<h2 id="foljder">Tio ackordföljder</h2>
<p>Spela varje ackord som ett långsamt arpeggio (en ton i taget, nedifrån och upp) och låt det klinga i ungefär fyra slag innan nästa. Knappen "Spela följden" visar och spelar hela följden på kartan. Vill du lära dig dem steg för steg, med fler följder? Öppna <a href="ova.html">övningsläget</a> på telefonen.</p>
{progs}

<h2 id="arpeggion">Så spelar du ackorden</h2>
<ul>
<li><strong>Arpeggio upp:</strong> lägsta tonen först (ofta en bottenton med tummen), sedan ovansidan med fingrarna.</li>
<li><strong>Bas + ackord:</strong> slå en bottenton (B2, E3) med tummen på slag 1, spela de andra tonerna på slag 2–4.</li>
<li><strong>Dubbelslag:</strong> två toner samtidigt, en per hand, t.ex. D3 + C#4 för Dmaj7-känsla.</li>
<li><strong>Låt klinga:</strong> ember steel har lång sustain. Dämpa med handflatan om ackorden går in i varandra för mycket.</li>
</ul>

<h2 id="grooves">Grooves för D Aegean</h2>
<p>Notation: <code>D</code> = Ding (D3), tonnamn = tonfält, <code>t</code> = ghost note, <code>-</code> = paus. Varje tecken är en åttondel.</p>
<div class="pattern">Grundgroove:    D  t  D4 t  D  t  F#4 t
Lydisk pendel:  D  t  F#4 t  A4 t  G#4 t
Med bas:        B2 t  D4 t  D  t  F#4 t  | E3 t  G#4 t  D  t  B3 t
6/8-vaggan:     D  t  t  A3 t  t  | D  t  t  C#4 t  t
Melodisk:       D  F#3 A3 C#4 | D  A3 C#4 G#4 | D  F#4 A4 C#5 | D  G#4 F#4 -</div>

<h2 id="ovningar">Övningar steg för steg</h2>
<ol>
<li><strong>Vecka 1:</strong> lär dig ovansidan. Spela D3 och sedan alla tonfält i ordning upp och ned med växelhand.</li>
<li><strong>Vecka 2:</strong> hitta undersidan. Spela B2, E3, G#3 och B3 med tummarna medan fingrarna vilar på ovansidan. Ett stativ gör det mycket lättare.</li>
<li><strong>Vecka 3:</strong> ackorden D, E och F#m som arpeggion. Använd knapparna ovan för att se var tonerna sitter.</li>
<li><strong>Vecka 4:</strong> den drömska följden (nr 1) med grundgroove mellan ackorden.</li>
<li><strong>Vecka 5:</strong> fråga och svar: spela en fras på ovansidan, svara med en bottenton.</li>
<li><strong>Vecka 6:</strong> improvisera fritt över följd 4 (lydisk vaggvisa). Håll D3 som puls och låt höger hand vandra.</li>
</ol>


<h2 id="duett">Spela tillsammans: vilken andra handpan passar?</h2>
<p>D Aegean 20 använder sju tonnamn: <strong>D, E, F#, G#, A, B och C#</strong> (samma som A-dur). En annan handpan som bara har toner ur den listan passar <strong>helt</strong> ihop med den. Ni kan spela fritt samtidigt utan att någon ton krockar. Oktaven spelar ingen roll.</p>
<div class="table-wrap"><table>
<thead><tr><th>Skala</th><th>Tonnamn</th><th>Passar?</th><th>Känsla tillsammans</th></tr></thead>
<tbody>
<tr><td><strong>F# Kurd</strong> (t.ex. F# Kurd 22)</td><td>F# G# A B C# D E</td><td>Ja, exakt samma sju toner</td><td>Samma toner men med F# som hem: mörkare moll mot din ljusa lydiska. Dess Ding F#3 är samma ton som ditt F#3-fält.</td></tr>
<tr><td><strong>F# Low Pygmy</strong></td><td>F# G# A C# E</td><td>Ja, alla toner finns</td><td>Pentatonisk och jordnära, perfekt som groove under din melodi.</td></tr>
<tr><td><strong>B Celtic / B Amara</strong></td><td>B C# D E F# A</td><td>Ja, alla toner finns</td><td>Varm moll, nära din B2-bas.</td></tr>
<tr><td><strong>C# Phrygian</strong></td><td>C# D E F# G# A B</td><td>Ja, samma sju toner</td><td>Spansk och mystisk färg.</td></tr>
<tr><td><strong>A-dur / A Ionian</strong></td><td>A B C# D E F# G#</td><td>Ja, samma sju toner</td><td>Glad dur, tydlig "hemma"-känsla.</td></tr>
<tr><td>D Kurd, D Amara</td><td>innehåller F, C och/eller B♭</td><td>Nej</td><td>Krockar med F#, C# och B.</td></tr>
</tbody></table></div>
<div class="callout" id="duett-test"><p><strong>Kolla en skala själv:</strong> skriv tonerna på den andra handpanen (t.ex. <code>F#3 G#3 A3 B3 C#4 D4 E4</code>).</p>
<p><input type="text" id="duett-in" aria-label="Toner på den andra handpanen" placeholder="F#3 G#3 A3 B3 C#4 D4 E4" style="width:100%;padding:10px;border-radius:10px;border:1px solid var(--border);background:var(--bg);color:var(--text);font-size:1rem"></p>
<p id="duett-out" aria-live="polite"></p></div>
<h3>Så spelar ni duett</h3>
<ol>
<li><strong>Stäm lika:</strong> båda ska vara stämda i samma referens, nästan alltid A = 440 Hz.</li>
<li><strong>Dela upp rollerna:</strong> en spelar groove och ackord, den andra melodi. Byt efter ett tag.</li>
<li><strong>Välj en följd:</strong> ta en följd i <a href="ova.html">övningsläget</a>, t.ex. F#m – D – A – E. Med en F# Kurd blir F#m "hemma" för den andra spelaren.</li>
<li><strong>Fråga och svar:</strong> en spelar fyra takter, den andra svarar med fyra.</li>
<li><strong>Lämna plats:</strong> två handpans klingar länge. Spela färre toner än när du spelar ensam.</li>
</ol>

<h2 id="tips">Tips för instrumentet</h2>
<ul>
<li><strong>B2</strong> är den djupaste tonen och sitter längst bort på undersidan. Använd den som golv i början av en fras.</li>
<li><strong>De högsta tonerna</strong> (F#5, G#5, A5) är små och sitter nära Dingen. Spela dem med en lätt fingertopp.</li>
<li><strong>Skötsel:</strong> ember steel är rostfritt och tåligt. Torka av efter spel och olja in någon gång i månaden (se <a href="skotsel.html">skötsel</a>).</li>
<li>All teknik i <a href="lar-dig-spela.html">grundkursen</a> fungerar på det här instrumentet.</li>
</ul>
"""
(ROOT / "src/d-aegean-20.html").write_text(page, encoding="utf-8")
print("d-aegean-20 genererad")
