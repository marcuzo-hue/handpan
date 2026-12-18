#!/usr/bin/env python3
"""Genererar övningsläget för D Aegean 20: assets/js/ova-data.js + src/ova.html.
Varje ackord kontrolleras mot tonerna på instrumentet och mot ackordets namn. Kör före build.py."""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
line = [l for l in (ROOT / "assets/js/scales.js").read_text().splitlines() if "'d-aegean-20'" in l][0]
ALL = set(json.loads(re.search(r"map: (\{.*?\}), chords", line).group(1)))

PC = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}
def pc(n): return PC[n[:-1]]

# Ackord: namn -> (rotton, intervall i halvtoner, voicing låg -> hög, känsla)
Q = {"": [0, 4, 7], "m": [0, 3, 7], "maj7": [0, 4, 7, 11], "m7": [0, 3, 7, 10], "7": [0, 4, 7, 10],
     "add9": [0, 4, 7, 2], "6": [0, 4, 7, 9], "maj9": [0, 4, 7, 11, 2], "m9": [0, 3, 7, 10, 2],
     "maj7#11": [0, 4, 7, 11, 6], "sus2": [0, 2, 7], "sus4": [0, 5, 7], "ø": [0, 3, 6, 10]}
CHORDS = {}
def ch(name, root, q, notes, feel, bass=None):
    want = {(PC[root] + i) % 12 for i in Q[q]} | ({PC[bass]} if bass else set())
    have = {pc(n) for n in notes}
    assert set(notes) <= ALL, (name, set(notes) - ALL)
    assert have == want, (name, notes)
    CHORDS[name] = {"notes": notes, "feel": feel}

ch("D", "D", "", ["D3", "F#3", "A3", "D4"], "Hemma. Ljust och stabilt.")
ch("D hög", "D", "", ["D4", "F#4", "A4", "D5"], "Samma D-dur som vanligt, men en oktav högre (D4, F#4, A4, D5). Bara ovansidan.")
ch("D topp", "D", "", ["D5", "F#5", "A5"], "De minsta fälten nära Dingen. Glittrar.")
ch("Dmaj7", "D", "maj7", ["D3", "F#3", "A3", "C#4"], "Drömskt och mjukt, själva Aegean-klangen.")
ch("Dmaj7 hög", "D", "maj7", ["D4", "F#4", "A4", "C#5"], "Dmaj7 i ljust läge, bara ovansidan.")
ch("Dmaj7#11", "D", "maj7#11", ["D3", "F#3", "A3", "C#4", "G#4"], "Det mest lydiska ackordet. Svävande, filmiskt.")
ch("Dmaj9", "D", "maj9", ["D3", "F#3", "A3", "C#4", "E4"], "Mjukt och öppet, som morgonljus.")
ch("Dadd9", "D", "add9", ["D3", "F#3", "A3", "E4"], "Luftigt, lite oskyldigt.")
ch("D6", "D", "6", ["D3", "F#3", "A3", "B3"], "Varmt och nostalgiskt.")
ch("Dsus2", "D", "sus2", ["D3", "E3", "A3", "D4"], "Öppet och ovisst, vill gärna bli D.")
ch("E", "E", "", ["E3", "B3", "E4", "G#4"], "Lyfter och vill framåt. Typiskt lydiskt mot D.")
ch("E/D", "E", "", ["D3", "E3", "G#3", "B3"], "E-dur med Dingen kvar i basen. Klassisk lydisk färg.", bass="D")
ch("E/D hög", "E", "", ["D3", "E4", "G#4", "B4"], "E/D med ljusa toner ovanpå Dingen.", bass="D")
ch("E7", "E", "7", ["E3", "G#3", "B3", "D4"], "Spänning som vill lösas upp till A.")
ch("Esus4", "E", "sus4", ["E3", "A3", "B3", "E4"], "Hänger kvar i luften innan E.")
ch("Eadd9", "E", "add9", ["E3", "G#3", "B3", "F#4"], "Ljust och glittrande.")
ch("F#m", "F#", "m", ["F#3", "A3", "C#4", "F#4"], "Vemodigt och varmt.")
ch("F#m hög", "F#", "m", ["F#4", "A4", "C#5", "F#5"], "Vemod i ljust läge, bara ovansidan.")
ch("F#m7", "F#", "m7", ["F#3", "A3", "C#4", "E4"], "Mjukt vemod, jazzigt.")
ch("F#m9", "F#", "m9", ["F#3", "A3", "C#4", "E4", "G#4"], "Sorgset men ljust, mycket ambient.")
ch("F#sus4", "F#", "sus4", ["F#3", "B3", "C#4", "F#4"], "Oupplöst, väntande.")
ch("A", "A", "", ["A3", "C#4", "E4", "A4"], "Glatt och öppet.")
ch("A hög", "A", "", ["A4", "C#5", "E5", "A5"], "Ljust och klingande.")
ch("Amaj7", "A", "maj7", ["A3", "C#4", "E4", "G#4"], "Ljust och romantiskt.")
ch("Aadd9", "A", "add9", ["A3", "B3", "C#4", "E4"], "Glatt med en touch av längtan.")
ch("Asus2", "A", "sus2", ["A3", "B3", "E4", "A4"], "Rent och öppet.")
ch("Bm", "B", "m", ["B2", "D3", "F#3", "B3"], "Melankoliskt och djupt, B2 längst ner.")
ch("Bm7", "B", "m7", ["B2", "D3", "F#3", "A3"], "Varmt och längtande.")
ch("Bm9", "B", "m9", ["B2", "D3", "F#3", "A3", "C#4"], "Mörkt men mjukt, filmiskt.")
ch("Bsus4", "B", "sus4", ["B2", "E3", "F#3", "B3"], "Djupt och oupplöst.")
ch("C#m", "C#", "m", ["C#4", "E4", "G#4", "C#5"], "Mystiskt och högt.")
ch("C#m7", "C#", "m7", ["C#4", "E4", "G#4", "B4"], "Glittrande och sorgset.")
ch("G#ø", "G#", "ø", ["G#3", "B3", "D4", "F#4"], "Ovanligt och spänt, filmmusik.")

# Följder: (nivå, titel, ackord, känsla, tips)
N, M, A = "Nybörjare", "Mellannivå", "Avancerad"
PROGS = [
 (N, "Bara ovansidan", ["D hög", "F#m hög", "Dmaj7 hög", "A hög"], "Ljust och enkelt.", "Alla toner sitter på ovansidan, så du behöver inte vända på något. Perfekt första följd."),
 (N, "Lydisk gunga", ["D", "E"], "Hela skalans hemlighet i två ackord.", "Växla långsamt. Lyssna på hur E får D att sväva. Spela varje ackord fyra gånger innan du byter."),
 (N, "Dingen stannar kvar", ["Dmaj7", "E/D"], "Meditativt, som vågor.", "Dingen D3 spelas i båda ackorden. Låt vänster hand vila på den och flytta bara höger hand."),
 (N, "Vemod och ljus", ["F#m", "E"], "Längtansfullt.", "F#m ligger nästan helt på ovansidan. E-dur hämtar basen under. Ta det lugnt med växlingen."),
 (N, "Hem och tillbaka", ["D", "A"], "Tryggt och glatt.", "Två ackord som delar tonen A3. Låt den ringa mellan ackorden."),
 (N, "Upp och ner", ["A", "E"], "Folkviseaktigt.", "Klassisk växling mellan tonika och dominant. Funkar till nästan alla enkla melodier."),
 (N, "Mörkt ankare", ["Bm", "A"], "Djupt och sorgset.", "Börja med B2 längst bort på undersidan. Det djupa golvet gör hela följden mörkare."),
 (N, "Öppna dörren", ["Dsus2", "D"], "Spänning som löses upp.", "Bara en ton ändras: E3 under blir F#3 ovanpå. Lyssna efter just den förändringen."),
 (N, "Moll möter dur", ["F#m", "D"], "Varmt vemod.", "F#m och D delar två toner (F#3 och A3). Därför låter bytet så mjukt."),
 (M, "Den drömska lydiska följden", ["Dmaj7", "E", "F#m7", "E"], "Kärnan i skalan. Svävande.", "Den viktigaste följden för just din handpan. Lär dig den utantill först."),
 (M, "Varm melankoli", ["Bm7", "A", "Dmaj7", "E"], "Börjar djupt och landar i ljus.", "Bm7 börjar på B2, sedan klättrar varje ackord uppåt. Följ ljuset."),
 (M, "Den svävande popföljden", ["F#m", "D", "A", "E"], "Som en stor poplåt, fast lydisk.", "Samma fyra ackord som i hundratals hits. Nynna gärna en melodi ovanpå."),
 (M, "Lydisk vaggvisa", ["D", "E/D", "D", "E/D hög"], "Mjukt och sövande.", "Håll Dingen som puls med vänster hand hela tiden. Höger hand flyttar bara mellan ackorden."),
 (M, "Popföljden", ["A", "E", "F#m", "D"], "Världens vanligaste ackordföljd.", "Allt du spelar ovanpå låter som en låt. Bra att improvisera över."),
 (M, "Kanon i D", ["D", "A", "Bm", "F#m"], "Högtidligt, bröllopskänsla.", "Början på den berömda kanonföljden. Bassen går nedåt: D, A, B, F#."),
 (M, "Melankolisk pop", ["Bm", "D", "A", "E"], "Längtansfullt men hoppfullt.", "Starta mörkt med B2 och låt E-dur i slutet lyfta tillbaka till början."),
 (M, "Längtan", ["F#m", "Bm", "E7", "A"], "Klassisk mollkadens som löser upp sig.", "E7 har D4 som vill falla till C#4 i A-dur. Lyssna efter upplösningen."),
 (M, "Klättraren", ["Bm", "C#m", "D", "E"], "Steg för steg uppåt, bygger spänning.", "Fyra ackord i rad uppåt i skalan. Öka styrkan lite för varje ackord."),
 (M, "Morgonluft", ["Dadd9", "A", "E", "F#m"], "Fräscht och öppet.", "Dadd9 har E4 under som gör det luftigt. Låt sista F#m klinga ut."),
 (M, "Vila och upplösning", ["A", "Esus4", "E", "A"], "Andas in, andas ut.", "Esus4 håller A3 kvar och E löser upp det till G#. Klassisk kyrklig vändning."),
 (M, "Nostalgi", ["D6", "E", "Dmaj7", "E"], "Som ett gammalt minne.", "D6 och Dmaj7 skiljer sig bara på en ton: B3 under eller C#4 ovanpå."),
 (M, "Djupet", ["Bm", "Bsus4", "Bm", "E"], "Mörkt och jordnära.", "Allt kretsar kring B2. Bsus4 flyttar D3 till E3, sedan tillbaka."),
 (A, "Filmmusik", ["Dmaj7#11", "Bm7", "F#m7", "E"], "Stort, öppet och filmiskt.", "Låt varje ackord klinga ut helt. Dmaj7#11 har G#4 som är den lydiska tonen."),
 (A, "Jazzigt ljus", ["Amaj7", "Dmaj7", "C#m7", "F#m7"], "Mjuka sjundeackord.", "Spela långsamma arpeggion och låt tonerna gå in i varandra."),
 (A, "Ljusets återkomst", ["G#ø", "C#m", "F#m", "Dmaj7#11"], "Ovanlig och vacker.", "Börjar spänt och slutar i det mest lydiska ackordet. Dra ut på sista ackordet."),
 (A, "Svävande nior", ["Dmaj9", "Eadd9", "F#m9", "E"], "Ambient och drömskt.", "Fem toner per ackord. Spela dem långsamt och jämnt, som regndroppar."),
 (A, "Ambient natt", ["Bm9", "Dmaj7", "E", "F#m9"], "Mörkt men mjukt.", "Perfekt för långa improvisationer. Lägg till höga toner (F#5, G#5, A5) mellan ackorden."),
 (A, "Episk", ["F#m", "C#m", "D", "A"], "Storslaget, som ett soundtrack.", "Spela kraftfullt på F#m och C#m, mjukare på D och A."),
 (A, "Fallande trappan", ["Dmaj7", "C#m7", "Bm7", "A"], "Lugnt nedåtgående.", "Grundtonerna går nedåt steg för steg: D, C#, B, A. Sakta ner mot slutet."),
 (A, "Väntan", ["F#sus4", "F#m", "Asus2", "A"], "Två spänningar som löses upp.", "Varje sus-ackord löses upp av nästa. Vänta lite extra på sus-ackorden."),
 (A, "Lydisk resa", ["D", "E", "F#m", "E", "Bm", "C#m", "D", "E"], "En hel låt i åtta ackord.", "Första halvan ljus, andra halvan mörkare. Spela den som en låtform."),
]
for _, t, cs, _, _ in PROGS:
    for c in cs: assert c in CHORDS, (t, c)

data = {"chords": CHORDS, "progs": [{"level": l, "title": t, "chords": cs, "mood": m, "tip": tip} for l, t, cs, m, tip in PROGS]}
(ROOT / "assets/js/ova-data.js").write_text("window.OVA_DATA = " + json.dumps(data, ensure_ascii=False) + ";\n", encoding="utf-8")

lst = "\n".join(f'<li><strong>{t}</strong> ({l.lower()}): {" – ".join(c.replace(" hög", " (högt)").replace(" topp", " (högst)") for c in cs)}</li>' for l, t, cs, _, _ in PROGS)
page = f"""---
title: Övningsläge D Aegean 20 – ackordföljder steg för steg
h1: Övningsläge: ackordföljder för D Aegean 20
crumb: Övningsläge
description: Övningsläge för D Aegean 20 att ha på mobilen medan du spelar: {len(PROGS)} ackordföljder steg för steg, var tonerna sitter, vilken hand och i vilken ordning, med tempo och loop.
keywords: D Aegean 20 övning, handpan ackordföljder, handpan övningsläge, lydiska ackordföljder, handpan steg för steg, handpan ackord mobil
layout: raw
scripts: assets/js/scales.js, assets/js/handpan-player.js, assets/js/ova-data.js, assets/js/ova.js
---
<div class="ova" id="ova">
 <h1 class="sr-only">Övningsläge: ackordföljder för D Aegean 20</h1>
 <div class="ova-top">
  <button type="button" class="ova-nav" data-act="prevProg" aria-label="Föregående följd">‹</button>
  <label class="ova-pick"><span class="sr-only">Välj följd</span><select id="ova-prog"></select></label>
  <button type="button" class="ova-nav" data-act="nextProg" aria-label="Nästa följd">›</button>
 </div>
 <p class="ova-links"><a href="ackord.html">Alla ackord och toner →</a> · <a href="aegean-kurs.html#trance-flow">Grooves i Malte Martens stil →</a></p>
 <p class="ova-meta"><span id="ova-level"></span> <span id="ova-mood"></span></p>
 <div class="ova-chips" id="ova-chips" role="group" aria-label="Ackorden i följden"></div>
 <div class="ova-now">
  <div><span class="ova-step" id="ova-stepno"></span><div class="ova-chord" id="ova-chord">Dmaj7</div></div>
  <div class="ova-beats" id="ova-beats" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
 </div>
 <p class="ova-feel" id="ova-feel"></p>
 <svg class="pan-svg ova-svg" id="ova-svg" viewBox="-66 -66 532 532" role="group" aria-label="Notkarta, ackordets toner är numrerade i spelordning"></svg>
 <p class="ova-legend"><span><i></i>ovansidan</span> <span><i class="u"></i>undersidan</span> <span><i class="l"></i>spela nu (siffran = ordning)</span></p>
 <ol class="ova-notes" id="ova-notes" aria-live="polite"></ol>
 <div class="ova-ctrl">
  <button type="button" class="ova-btn" data-act="prev" aria-label="Föregående ackord">◀</button>
  <button type="button" class="ova-btn main" data-act="play" id="ova-play">▶ Spela</button>
  <button type="button" class="ova-btn" data-act="next" aria-label="Nästa ackord">▶▶</button>
 </div>
 <div class="ova-ctrl two">
  <button type="button" class="ova-btn" data-act="auto" id="ova-auto" aria-pressed="false">⟳ Spela hela följden</button>
  <button type="button" class="ova-btn" data-act="mode" id="ova-mode" aria-pressed="false">Ton för ton</button>
 </div>
 <label class="ova-tempo">Spelsätt <select id="ova-style" class="ova-style">
  <option value="arp">Arpeggio (en ton i taget)</option>
  <option value="trance">Trance hand till hand (Malte Marten-stil)</option>
  <option value="332">3-3-2-rytm (Malte Marten-stil)</option>
  <option value="half">Halvtempo (Malte Marten-stil)</option>
  <option value="ping">Pingpong (Malte Marten-stil)</option>
  <option value="zigzag">Zigzag (Malte Marten-stil)</option>
  <option value="wave">Vågen upp och ner (Malte Marten-stil)</option>
  <option value="poly">Polyrytm 3 mot 4 (Malte Marten-stil)</option>
  <option value="sync">Synkoperad trance (Malte Marten-stil)</option>
  <option value="dream">Drömskt med hålltoner (Malte Marten-stil)</option>
 </select></label>
 <div class="ktoks ova-pat" id="ova-pat" hidden></div>
 <label class="ova-tempo">Tempo <input type="range" id="ova-bpm" min="30" max="120" step="5" value="60"> <output id="ova-bpmv">60</output> bpm</label>
 <p class="ova-tip" id="ova-tip"></p>
 <details class="ova-help">
  <summary>Så använder du övningsläget</summary>
  <ol>
   <li>Välj en följd högst upp. Börja med <strong>Nybörjare</strong>.</li>
   <li>Kartan visar ditt instrument ovanifrån. Närmast dig är nederkanten. Fälten med streckad kant sitter på <strong>undersidan</strong>.</li>
   <li>Tonerna som lyser är ackordet just nu. <strong>Siffran</strong> visar i vilken ordning du slår dem, och listan under kartan säger vilken hand.</li>
   <li>Tryck <strong>▶ Spela</strong> för att höra ackordet, och <strong>▶▶</strong> för nästa ackord.</li>
   <li><strong>Ton för ton</strong>: varje tryck på ▶▶ går fram en ton i taget. Bra när du lär dig var tonerna sitter.</li>
   <li><strong>Spela hela följden</strong> loopar följden i valt tempo. Spela med och sänk tempot om det går för fort. Skärmen hålls tänd medan den spelar.</li>
   <li><strong>(högt)</strong> efter ett ackord betyder samma ackord spelat med de högre tonerna. D och D (högt) låter likadant fast i olika läge, och visas därför på olika ställen på kartan.</li>
   <li>V = vänster hand, H = höger hand. Det är ett förslag efter var fältet sitter, gör det som känns bekvämt.</li>
  </ol>
  <p>Ny på instrumentet? Börja med <a href="aegean-kurs.html">kursen</a>. Mer om skalan, alla ackord och grooves: <a href="d-aegean-20.html">guiden till D Aegean 20</a>.</p>
 </details>
 <details class="ova-help">
  <summary>Alla {len(PROGS)} följder</summary>
  <ol>
{lst}
  </ol>
 </details>
</div>
"""
(ROOT / "src/ova.html").write_text(page, encoding="utf-8")
print(f"övningsläge: {len(CHORDS)} ackord, {len(PROGS)} följder")
