#!/usr/bin/env python3
"""Genererar src/aegean-kurs.html: steg-för-steg-kurs för D Aegean 20.
Alla toner i alla övningar kontrolleras mot instrumentets notkarta. Kör före build.py."""
import json, re, html
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
line = [l for l in (ROOT / "assets/js/scales.js").read_text().splitlines() if "'d-aegean-20'" in l][0]
ALL = set(json.loads(re.search(r"map: (\{.*?\}), chords", line).group(1)))
BOTTOM = {"B2", "E3", "G#3", "B3", "E4", "B4", "E5"}
TOP = ALL - BOTTOM

def check(pat):
    for tok in pat.split():
        if tok in ("t", "-", "_", "|", "D"): continue
        for n in tok.split("+"):
            assert n in ALL, (pat, n)
    return pat

# Steg: ("titel", "text", mönster, tempo i slag/min (varje tecken = åttondel), händer eller None)
# Spel: ("titel", "text", {"game": [toner]})
L = []
def lesson(slug, title, goal, intro, steps, mistakes, done):
    for s in steps:
        if isinstance(s[2], str): check(s[2])
        else: assert set(s[2]["game"]) <= ALL
    L.append(dict(slug=slug, title=title, goal=goal, intro=intro, steps=steps, mistakes=mistakes, done=done))

lesson("forsta-slaget", "Första slaget: Dingen",
 "Få en ren, klingande ton ur Dingen med båda händerna.",
 "<p>Sätt dig bekvämt med handpanen i knät eller på ett stativ, med <strong>F#3</strong> (det stora fältet närmast Dingen) mot dig. Dingen är den stora kupolen i mitten och instrumentets grundton, D3.</p><p><strong>Tekniken:</strong> slå med fingertoppen eller de två yttersta lederna av pek-, lång- och ringfingret tillsammans. Tänk dig att plattan är en <em>het spisplatta</em>: fingrarna studsar upp direkt. Rörelsen kommer från handleden, inte från armen. Slå nära kanten av kupolen, inte mitt på.</p>",
 [("Ett slag i taget", "Slå Dingen, lyssna tills tonen nästan dött ut, slå igen. Pröva båda händerna. Låter det dovt? Då ligger fingrarna kvar för länge.", "D _ _ _ D _ _ _ D _ _ _ D _ _ _", 60, "V . . . V . . . H . . . H . . ."),
  ("Växla hand", "Vänster, höger, vänster, höger. Båda händerna ska låta exakt lika. Räkna högt: ett, två, tre, fyra.", "D _ D _ D _ D _", 70, "V . H . V . H ."),
  ("Ghost notes", "En ghost note (t) är ett mycket lätt knack med fingertoppen på kanten, nästan ohörbart. Det fyller ut rytmen mellan tonerna. Dingen med vänster, knacken med höger.", "D t D t D t D t", 70, "V H V H V H V H"),
  ("Puls med paus", "Dingen på ettan, knack emellan och en paus på slutet. Det här är grunden i nästan all handpanrytm.", "D t t D t t D -", 75, "V H V H V H V .")],
 ["Fingrarna ligger kvar på ytan, så tonen dämpas.", "Slår med hela armen. Det blir hårt och tröttande.", "Slår mitt på kupolen i stället för nära kanten."],
 "Du får en ren ton varje gång, med båda händerna, i lugnt tempo.")

lesson("sicksacken", "Ovansidan: sicksacken",
 "Hitta de nio stora tonfälten på ovansidan och förstå varför handen växlar av sig själv.",
 "<p>Tonfälten på ovansidan sitter i <strong>sicksack</strong> runt Dingen: lägsta tonen F#3 närmast dig, nästa (A3) till vänster, nästa (C#4) till höger och så vidare uppåt. Det betyder att du <strong>växlar hand för varje ton</strong> när du spelar skalan. Kartan visar vilken hand som är närmast: V eller H.</p><p>Titta på kartan medan du spelar. Siffran och färgen visar vilken ton som är på tur.</p>",
 [("Tre första tonerna", "Ding, F#3, A3, C#4. Det här är ett Dmaj7-ackord, själva grundklangen i din skala.", "D _ F#3 _ A3 _ C#4 _", 60, None),
  ("Hela skalan uppåt", "Från Dingen till D5. Se hur höger och vänster byter av varandra.", "D F#3 A3 C#4 D4 F#4 G#4 A4 C#5 D5 _ _", 70, None),
  ("Och nedåt igen", "Samma väg tillbaka. Låt sista Dingen klinga ut.", "D5 C#5 A4 G#4 F#4 D4 C#4 A3 F#3 D _ _", 70, None),
  ("Par", "Två grannar i taget. Bra för att bygga in avstånden i händerna.", "F#3 A3 F#3 A3 | A3 C#4 A3 C#4 | C#4 D4 C#4 D4 | D4 F#4 D4 F#4", 80, None),
  ("Hitta tonen: ovansidan", "Kartan säger en ton, du trycker på rätt fält. Tio rundor. Försök sedan blunda och hitta tonen på riktiga instrumentet.", {"game": ["F#3", "A3", "C#4", "D4", "F#4", "G#4", "A4", "C#5", "D5"]}, 0, None)],
 ["Tittar på händerna i stället för att lyssna. Lyssna efter att varje ton är jämnstark.", "Slår för hårt på de mindre fälten. Mindre fält behöver mindre kraft."],
 "Du kan spela skalan upp och ner utan att titta på kartan.")

lesson("hoga-toner", "De höga tonerna nära Dingen",
 "Spela F#5, G#5 och A5, de minsta fälten mellan Dingen och toppen.",
 "<p>Din Aegean 20 har tre extra små fält innanför ringen: <strong>F#5, G#5 och A5</strong>. De är små och höga och behöver <strong>en enda lätt fingertopp</strong>, gärna pek- eller långfingret. Ju mindre fält, desto mindre och snabbare slag.</p>",
 [("Lätt som en droppe", "Ding och de tre höga, sedan tillbaka. Låt dem pingla.", "D _ F#5 _ G#5 _ A5 _ | G#5 _ F#5 _ D _ _ _", 70, None),
  ("Kontrast djupt och högt", "Ding, högt, Ding, högt. Hör hur stort omfång instrumentet har.", "D A5 D G#5 D F#5 D -", 80, None),
  ("Glitter över groove", "Vänster håller Dingen, höger pinglar. Detta används mycket i drömska stycken.", "D t A5 t D t G#5 F#5", 75, "V H H H V H H H")],
 ["Slår med flera fingrar på ett litet fält, så tonen kvävs.", "Missar fältet och träffar Dingen. Sikta på mitten av det lilla fältet."],
 "De höga tonerna låter klara och rena även när du spelar lätt.")

lesson("undersidan", "Undersidan: sju bottentoner",
 "Hitta och spela bottentonerna B2, E3, G#3, B3, E4, B4 och E5.",
 "<p>Din handpan har <strong>sju toner på undersidan</strong> (streckad kant på kartan). De sitter ungefär under den plats där de visas. <strong>B2</strong>, den djupaste av alla, sitter längst bort från dig. <strong>E3</strong> sitter nere till vänster och <strong>G#3</strong> nere till höger.</p><p><strong>Så når du dem:</strong> i knät lutar du instrumentet lite och sträcker fingrarna under kanten. Med stativ är det lättare: handen glider in under kanten, och du slår med fingertopparna eller tummens sida. Börja långsamt och känn efter fälten med handen innan du slår.</p>",
 [("Hitta B2", "Den djupaste tonen. Spela B2, låt den klinga, svara med Dingen.", "B2 _ _ _ D _ _ _ B2 _ _ _ D _ _ _", 60, None),
  ("Vänster och höger under", "E3 sitter till vänster under, G#3 till höger under. Växla med Dingen.", "E3 _ D _ G#3 _ D _", 65, None),
  ("Fråga och svar", "Ovansidan frågar, undersidan svarar. Det här är grunden till många låtar på din skala.", "D F#3 A3 _ B3 _ _ _ | D C#4 D4 _ E4 _ _ _", 70, None),
  ("Hitta tonen: undersidan", "Nu bara bottentonerna. Tänk på var de sitter i förhållande till Dingen.", {"game": ["B2", "E3", "G#3", "B3", "E4", "B4", "E5"]}, 0, None)],
 ["Vänder på hela instrumentet. Det räcker att luta det lite.", "Slår för hårt på undersidan. Den låter mer än du tror."],
 "Du hittar B2, E3 och G#3 utan att titta.")

lesson("forsta-groove", "Första groove",
 "Spela en jämn groove där Dingen bär pulsen och ghost notes fyller ut.",
 "<p>En <strong>groove</strong> är en rytm som upprepas. På handpan bygger man den med Dingen som bas, ett par tonfält och ghost notes (t) emellan. Varje tecken är en åttondel: räkna <em>1 och 2 och 3 och 4 och</em>.</p><p>Börja på lägsta tempot. Tryck <strong>⟳ Öva</strong> så loopar mönstret. Höj tempot med reglaget först när det sitter.</p>",
 [("Grundgroove", "Ding, knack, D4, knack, Ding, knack, F#4, knack. Upprepa minst tio gånger.", "D t D4 t D t F#4 t", 70, None),
  ("Lydisk pendel", "Samma rytm men med de ljusa tonerna. G#4 ger den lydiska färgen.", "D t F#4 t A4 t G#4 t", 75, None),
  ("Med bas under", "Lägg till bottentoner på ettan. Nu låter det som ett band.", "B2 t D4 t D t F#4 t | E3 t G#4 t D t B3 t", 70, None),
  ("Vaggan i 6/8", "Räkna 1 2 3 4 5 6 med betoning på 1 och 4. Vaggande och keltiskt.", "D t t A3 t t | D t t C#4 t t", 80, None)],
 ["Rusar. Använd ⟳ Öva och spela med.", "Ghost notes blir för starka. De ska nästan bara höras."],
 "Du kan hålla grundgroovet i en hel minut utan att tappa takten.")

lesson("ackord", "Ackord som arpeggion",
 "Spela tre grundackord som arpeggion och byta mellan dem.",
 "<p>Ett <strong>arpeggio</strong> är ett ackord som spelas en ton i taget, nedifrån och upp. På handpan är det det vanligaste sättet att spela ackord. Din skala har tre ackord som är viktigast att kunna:</p><ul><li><strong>D</strong> (D, F#, A): hemma, ljust.</li><li><strong>E</strong> (E, G#, B): lyfter. Det är E-dur mot D som gör skalan lydisk och svävande.</li><li><strong>F#m</strong> (F#, A, C#): vemodigt och varmt.</li></ul>",
 [("D-dur", "Ding, F#3, A3, D4. Alla på ovansidan.", "D3 F#3 A3 D4 _ _ _ _", 60, None),
  ("E-dur", "E3 under till vänster, B3 under, E4 under till höger, G#4 ovanpå.", "E3 B3 E4 G#4 _ _ _ _", 60, None),
  ("F#-moll", "F#3, A3, C#4, F#4. Sicksack uppåt.", "F#3 A3 C#4 F#4 _ _ _ _", 60, None),
  ("Byt mellan D och E", "Den lydiska gungan. Lyssna på hur E-dur får allt att sväva.", "D3 F#3 A3 D4 _ _ _ _ | E3 B3 E4 G#4 _ _ _ _", 60, None),
  ("Din första ackordföljd", "D – E – F#m – E. Fortsätt sedan i Övningsläget där alla 31 följder finns.", "D3 F#3 A3 D4 _ _ _ _ | E3 B3 E4 G#4 _ _ _ _ | F#3 A3 C#4 F#4 _ _ _ _ | E3 B3 E4 G#4 _ _ _ _", 60, None)],
 ["Spelar för fort mellan ackorden. Låt varje ackord klinga lika länge.", "Glömmer bottentonerna i E-dur. Kolla kartan."],
 "Du kan spela D – E – F#m – E i jämnt tempo.")

lesson("melodier", "Första melodierna",
 "Spela kända melodier och förstå att din handpan kan spela låtar.",
 "<p>Din skala har samma toner som A-dur, så många kända melodier går att spela i A. Här är fyra gamla folkvisor (fria att spela). <strong>_</strong> betyder att du håller tonen ett slag till.</p><p>Tryck <strong>▶ Lyssna</strong> först och följ kartan. Spela sedan själv, långsamt. Det gör inget om det blir fel, det hör du direkt.</p>",
 [("Blinka lilla", "Start på A4, upp till E5 under kanten och F#5 nära Dingen.", "A4 _ A4 _ E5 _ E5 _ | F#5 _ F#5 _ E5 _ _ _ | D5 _ D5 _ C#5 _ C#5 _ | B4 _ B4 _ A4 _ _ _", 90, None),
  ("Gubben Noak", "Svensk klassiker. B4 sitter under, uppe till höger.", "A4 _ A4 _ A4 _ C#5 _ | B4 _ B4 _ B4 _ D5 _ | C#5 _ C#5 _ B4 _ B4 _ | A4 _ _ _ _ _ _ _", 100, None),
  ("Broder Jakob", "Spela den som kanon med någon annan: den andra börjar när du är på tredje raden.", "A3 _ B3 _ C#4 _ A3 _ | A3 _ B3 _ C#4 _ A3 _ | C#4 _ D4 _ E4 _ _ _ | C#4 _ D4 _ E4 _ _ _ | E4 F#4 E4 D4 C#4 _ A3 _ | E4 F#4 E4 D4 C#4 _ A3 _ | A3 _ E3 _ A3 _ _ _", 100, None),
  ("Glädjens hymn", "Beethovens melodi. Fem toner som ligger nära varandra.", "C#4 _ C#4 _ D4 _ E4 _ | E4 _ D4 _ C#4 _ B3 _ | A3 _ A3 _ B3 _ C#4 _ | C#4 _ _ B3 B3 _ _ _", 100, None),
  ("Amazing Grace", "Lugn vals i tretakt. Låt tonerna klinga.", "E3 _ | A3 _ _ _ C#4 A3 | C#4 _ _ _ B3 _ | A3 _ _ _ F#3 _ | E3 _ _ _ E3 _ | A3 _ _ _ C#4 A3 | C#4 _ _ _ B3 _ | E4 _ _ _ _ _", 90, None)],
 ["Försöker spela hela låten direkt. Ta en rad i taget.", "Stressar på hålltonerna. Låt dem vara långa."],
 "Du kan spela minst en melodi från början till slut.")

lesson("lydisk-farg", "Den lydiska färgen",
 "Höra och använda G#, tonen som gör din skala unik.",
 "<p>Din skala är <strong>D-lydisk</strong>: som D-dur men med <strong>G#</strong> i stället för G. Den höjda tonen ger den ljusa, svävande, nästan filmiska känslan. Det är den du ska lära dig att använda medvetet.</p><p>Spela först D och A, sedan G# och lyssna på hur det \"lyfter\". G# finns på tre ställen: <strong>G#3</strong> under, <strong>G#4</strong> uppe till vänster och <strong>G#5</strong> nära Dingen.</p>",
 [("Lyft och landa", "G# vill gärna gå upp till A. Det är ett av skalans vackraste steg.", "D3 A3 G#4 A4 _ _ _ _ | D3 A3 G#4 F#4 _ _ _ _", 70, None),
  ("Dmaj7#11", "Det mest lydiska ackordet: D, F#, A, C# och G#.", "D3 F#3 A3 C#4 G#4 _ _ _", 60, None),
  ("Egeiska vågor", "En melodi skriven för din skala. Lugnt, låt allt klinga.", "D3 _ A3 _ C#4 _ G#4 _ | A4 _ _ _ F#4 _ _ _ | D3 _ A3 _ C#4 _ E4 _ | F#4 _ G#4 _ A4 _ _ _ | D5 _ C#5 _ A4 _ G#4 _ | F#4 _ _ _ D4 _ _ _ | D3 _ F#3 _ A3 _ C#4 _ | D4 _ _ _ _ _ _ _", 80, None)],
 ["Slutar fraser på G#. Det låter oavslutat (vilket kan vara snyggt, men gör det med avsikt)."],
 "Du hör skillnad på när G# är med och inte.")

lesson("groove-ackord", "Groove och ackord tillsammans",
 "Spela ackordföljder med groove, så det låter som en låt.",
 "<p>Nu sätter vi ihop det du kan. Varje takt har ett ackord: en <strong>bas</strong> på ettan, ackordets toner emellan och ghost notes som håller rytmen.</p>",
 [("D och E med groove", "Två takter. Basen först, sedan ackordtoner.", "D t F#4 t A3 t F#4 t | E3 t G#4 t B3 t G#4 t", 70, None),
  ("Den drömska följden med groove", "Dmaj7 – E – F#m7 – E. Den viktigaste följden för din skala.", "D t C#4 t A3 t F#3 t | E3 t G#4 t B3 t E4 t | F#3 t C#4 t A3 t E4 t | E3 t G#4 t B3 t G#4 t", 70, None),
  ("Melankolisk pop", "Bm – D – A – E. Börjar djupt med B2.", "B2 t F#3 t D4 t F#3 t | D t A3 t F#4 t A3 t | A3 t C#4 t E4 t C#4 t | E3 t B3 t G#4 t B3 t", 75, None)],
 ["Tappar ghost notes vid ackordbyte. Håll rytmen även när händerna flyttar."],
 "Du kan spela den drömska följden med groove i två minuter.")

lesson("trance-flow", "Trance och flow i Malte Martens anda",
 "Spela flytande hand-till-hand-grooves av den typ som Malte Marten är känd för.",
 "<p>Malte Marten spelar oftast på Ayasa-instrument i ember steel, samma tillverkare och material som din handpan. Han har även varit med och tagit fram en utökad durskala hos Ayasa. Vi har inte hittat någon källa som visar exakt vilket mönster han spelar på just Aegean, och hans egna lektioner är betalkurser. Därför har vi skrivit egna mönster <strong>i hans stil</strong>, anpassade till din skala. De bygger på idéer som han själv lyfter fram i sina kurser: <em>trance-groove</em>, <em>hand till hand</em>, <em>3-3-2</em>, <em>halvtempo</em>, <em>pingpong</em> och lugna, meditativa mönster.</p><p><strong>Hand till hand</strong> betyder att händerna turas om hela tiden, V H V H, utan uppehåll. Mönstren är byggda så att varje ton ligger på den sida där handen redan är. Börja långsamt med ⟳ Öva och låt rörelsen bli jämn innan du ökar tempot. Vill du lära dig hans egna mönster finns hans kurser hos Malte Marten Method och Master the Handpan.</p>",
 [("Trance-puls hand till hand", "Händerna turas om hela tiden. Vänster tar Dingen och A3, höger tar F#3, C#4 och F#4. Knacken (t) fyller luckorna.", "D F#3 t C#4 D t A3 F#4", 70, "V H V H V H V H"),
  ("3-3-2", "Betoning på slag 1, 4 och 7 av åtta: en rytm som rullar framåt. Spela de betonade tonerna tydligt och knacken mjukt.", "D t t A4 t t G#4 t | D t t C#4 t t A3 t", 75, "V H V H V H V H V H V H V H V H"),
  ("Halvtempo", "Samma puls men hälften så många toner. Ger luft och ett tungt, lugnt sväng.", "D t t t F#4 t t t | D t A3 t F#4 t t t", 75, "V H V H H V H V V H V H H V H V"),
  ("Pingpong", "Dingen mot en ton som vandrar nedåt. Vänster håller Dingen, höger går längs fälten.", "D A4 D F#4 D C#4 D F#3", 80, "V H V H V H V H"),
  ("Drömsk arpeggio över bas", "Börja på B2 under, klättra sedan upp genom Dmaj7#11-färgen. Låt allt klinga.", "B2 _ F#3 A3 C#4 G#4 A4 _ | E3 _ G#3 B3 E4 G#4 C#5 _", 70, None),
  ("Meditativt mönster", "Tre toner som återkommer, med små förändringar. Spela mjukt och andas med rytmen.", "D _ A3 _ C#4 _ _ _ | D _ A3 _ E4 _ _ _ | D _ F#3 _ C#4 _ G#4 _ | D _ _ _ _ _ _ _", 60, None),
  ("Lägg ihop: groove plus melodi", "Trance-pulsen med en meloditon på slutet av varje takt. När det sitter kan du byta meloditonerna fritt.", "D F#3 t C#4 D t A3 F#4 | D F#3 t C#4 D t G#4 A4 | D F#3 t C#4 D t A3 C#5 | D F#3 t C#4 D t D4 F#4", 70, "V H V H V H V H V H V H V H V H V H V H V H V V V H V H V H V H")],
 ["Tappar takten när händerna byter sida. Spela långsammare tills rörelsen är jämn.", "Spelar knacken lika hårt som tonerna. Knacken ska bara höras svagt."],
 "Du kan spela trance-pulsen i två minuter och lägga en egen melodi ovanpå.")

lesson("fler-grooves", "Fler grooves i Malte Martens anda",
 "Bygga ett större förråd av flytande mönster: zigzag, vågor, polyrytm, synkoper, basgrooves och höga glitter.",
 "<p>Fler egna mönster <strong>i Malte Martens stil</strong>, skrivna för din D Aegean 20. Det är inte hans exakta mönster, de finns i hans betalkurser. Ta ett mönster i taget, spela det med ⟳ Öva tills det sitter och byt sedan fritt mellan dem. Då får du många olika stämningar ur samma ackord.</p><p><strong>Tips:</strong> välj samma spelsätt i <a href=\"ova.html\">Övningsläget</a>, under Spelsätt. Då spelas mönstret på alla 31 ackordföljder.</p>",
 [("Zigzag", "Två steg upp, ett tillbaka. Händerna växlar av sig själva tack vare sicksacken.", "D F#3 A3 F#3 C#4 A3 D4 C#4", 80, None),
  ("Vågen", "Upp genom Dmaj7 och ner igen, som en våg. Jämnt och mjukt.", "D F#3 A3 C#4 D4 C#4 A3 F#3", 75, None),
  ("Polyrytm 3 mot 4", "Dingen kommer var tredje åttondel, medan takten har fyra slag. Det ger en rullande känsla som är typisk för trance-handpan.", "D t F#4 D t A4 D t | D t C#4 D t G#4 D t", 75, None),
  ("Synkoperad trance", "Tonerna hamnar mellan slagen. Räkna högt 1-och-2-och för att hålla pulsen.", "D t A3 t t F#4 C#4 t | D t A3 t t G#4 A4 t", 75, None),
  ("Basgroove med undersidan", "B2 och E3 under ger tung bas, höga toner svarar ovanpå.", "B2 t F#4 t E3 t G#4 t | B2 t A4 t E3 t C#5 t", 70, None),
  ("Vaggande flow i 6/8", "Sex åttondelar per takt, betoning på 1 och 4.", "D t A3 C#4 t A3 | D t F#4 G#4 t F#4", 80, None),
  ("Höga glitter", "De små fälten nära Dingen faller nedåt som droppar. Spela med en lätt fingertopp.", "D t A5 G#5 F#5 t D5 t | D t A5 G#5 F#5 t C#5 t", 75, None),
  ("Drömskt med hålltoner", "Varannan åttondel är tyst. Låt tonerna klinga ut och gå från Dmaj7-färg till E-dur.", "D _ C#4 _ G#4 _ A4 _ | E3 _ B3 _ G#4 _ F#4 _", 60, None)],
 ["Försöker lära sig alla på en gång. Ett mönster per dag räcker.", "Polyrytmen: tappar räkningen. Räkna 1-2-3 för Dingen och tryck foten på varje slag."],
 "Du kan byta mellan tre olika mönster utan att stanna.")

lesson("skapa", "Improvisera och skapa",
 "Spela fritt och bygga ett eget stycke.",
 "<p>Det fina med din skala: <strong>alla 20 toner passar ihop</strong>. Det finns inga fel toner, bara olika färger. Improvisation handlar om att <em>begränsa sig</em> och lyssna.</p><ol><li><strong>Tre toner:</strong> improvisera i två minuter med bara Ding, F#4 och A4.</li><li><strong>Fråga och svar:</strong> spela en kort fras på ovansidan, svara med en bottenton.</li><li><strong>Eko:</strong> spela en fras på fyra slag, upprepa den exakt, ändra sista tonen.</li><li><strong>Form A–B–A:</strong> A är ett groove du kan, B är en ackordföljd från Övningsläget, sedan tillbaka till A. Nu har du ett stycke!</li><li><strong>Berättelse:</strong> välj en känsla (gryning, havet, regn) och gestalta den i en minut.</li></ol><p>Spela in dig själv med telefonen en gång i veckan. Du kommer att höra framstegen.</p>",
 [("Tre toner", "Ett exempel med bara Ding, F#4 och A4. Spela sedan ditt eget.", "D _ F#4 A4 D _ A4 F#4 | D _ F#4 _ A4 _ _ _", 75, None),
  ("Fråga och svar", "Ovansidan frågar, undersidan svarar.", "D F#4 G#4 A4 _ _ B3 _ | D A4 G#4 F#4 _ _ E3 _", 75, None),
  ("Hitta alla 20", "Slutprovet: alla toner på hela instrumentet.", {"game": sorted(ALL)}, 0, None)],
 [],
 "Du kan spela ett eget stycke på en minut med början, mitt och slut.")

# ---- HTML ----
def esc(s): return html.escape(s, quote=True)
nav = "".join(f'<a class="kl-chip" href="#{l["slug"]}" data-l="{i}"><b>{i+1}</b><span>{l["title"]}</span></a>' for i, l in enumerate(L))
secs = []
for i, l in enumerate(L):
    steps = []
    for j, s in enumerate(l["steps"]):
        title, text, pat, bpm, hands = s
        sid = f'{l["slug"]}-{j+1}'
        if isinstance(pat, dict):
            steps.append(f'<div class="kstep game" id="{sid}" data-game="{" ".join(pat["game"])}"><h3><span class="kn">{j+1}</span>{title}</h3><p>{text}</p></div>')
        else:
            steps.append(f'<div class="kstep" id="{sid}" data-pat="{esc(pat)}" data-bpm="{bpm}"' + (f' data-hands="{hands}"' if hands else "") +
                         f'><h3><span class="kn">{j+1}</span>{title}</h3><p>{text}</p><pre class="pattern kpat">{esc(pat)}</pre></div>')
    mis = ("<div class=\"kmis\"><strong>Vanliga misstag</strong><ul>" + "".join(f"<li>{m}</li>" for m in l["mistakes"]) + "</ul></div>") if l["mistakes"] else ""
    secs.append(f'''<section class="klesson" id="{l["slug"]}" data-l="{i}">
<p class="kl-num">Lektion {i+1} av {len(L)}</p>
<h2>{l["title"]}</h2>
<p class="kgoal"><strong>Mål:</strong> {l["goal"]}</p>
{l["intro"]}
{"".join(steps)}
{mis}
<p class="kdone"><strong>Du är klar när:</strong> {l["done"]}</p>
<div class="kl-next"></div>
</section>''')

page = f"""---
title: Kurs för D Aegean 20 – från första slaget till ackordföljder
h1: Kurs: spela D Aegean 20 steg för steg
crumb: Kurs D Aegean 20
description: Gratis steg-för-steg-kurs för handpan i D Aegean 20 (D-lydisk, 20 toner): {len(L)} lektioner från första slaget till grooves, trance-grooves, ackordföljder, melodier och improvisation. Interaktiv notkarta som visar ton, hand och ordning. Fungerar på mobil och iPad.
keywords: D Aegean 20 kurs, handpan kurs, handpan nybörjare, lära sig handpan, Aegean handpan, handpan lektioner, handpan melodier, handpan ackord, handpan bottentoner, handpan på iPad
layout: raw
scripts: assets/js/scales.js, assets/js/handpan-player.js, assets/js/aegean-map.js, assets/js/kurs.js
---
<div class="kurs" id="kurs">
 <div class="kmap" id="kmap">
  <svg class="pan-svg ova-svg" id="kurs-svg" role="group" aria-label="Notkarta för D Aegean 20, tryck för att spela"></svg>
  <div class="kmap-bar">
   <span class="kmap-now" id="kmap-now" aria-live="polite">Tryck på en ton eller ▶ Lyssna</span>
   <label class="ktempo"><span class="tl">Tempo</span> <input type="range" id="kurs-tempo" min="50" max="150" step="10" value="100"> <output id="kurs-tempov">100 %</output><span class="sr-only">tempo</span></label>
  </div>
 </div>
 <div class="kmain">
  <h1>Kurs: spela D Aegean 20 steg för steg</h1>
  <p class="lead">{len(L)} korta lektioner från första slaget till egna stycken, gjorda för just din handpan. Kartan visar var varje ton sitter, vilken hand som ligger närmast och vad som ska spelas nu. Ha telefonen eller iPaden bredvid instrumentet.</p>
  <div class="kprog"><div class="kprog-bar"><i id="kprog-fill"></i></div><span id="kprog-txt"></span></div>
  <details class="ova-help"><summary>Så fungerar kursen</summary><ol>
   <li>Ta en lektion i taget, gärna en per dag eller några dagar. 15 minuter om dagen räcker långt.</li>
   <li>Varje övning har <strong>▶ Lyssna</strong> (hör och se den en gång) och <strong>⟳ Öva</strong> (loopar så du kan spela med). Kartan visar tonen som är på tur.</li>
   <li>Under mönstret står vilken hand som ligger närmast: V = vänster, H = höger. Det är ett förslag.</li>
   <li>Sänk tempot med reglaget vid kartan om det går för fort.</li>
   <li>Bocka av <strong>✓ Jag kan det</strong> när det sitter. Telefonen kommer ihåg var du är.</li>
   <li>Tecken: <code>D</code> = Ding, <code>t</code> = ghost note (lätt knack), <code>_</code> = håll tonen, <code>-</code> = paus, <code>|</code> = ny takt.</li>
  </ol></details>
  <nav class="klist" aria-label="Lektioner">{nav}</nav>
  {"".join(secs)}
  <p class="callout">Klar med kursen? Fortsätt i <a href="ova.html">Övningsläget</a> med 31 ackordföljder, läs <a href="d-aegean-20.html">guiden till D Aegean 20</a> och den allmänna <a href="lar-dig-spela.html">grundkursen</a>.</p>
 </div>
</div>
"""
(ROOT / "src/aegean-kurs.html").write_text(page, encoding="utf-8")
print(f"kurs: {len(L)} lektioner, {sum(len(l['steps']) for l in L)} övningar")
