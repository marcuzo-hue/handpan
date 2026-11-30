/* Skaldata för den virtuella handpanen. Tonfält listas från lägsta till högsta.
   Layouter varierar mellan tillverkare – detta är vanliga standardvarianter. */
window.HANDPAN_SCALES = {
  'd-aegean-20':   { name: 'D Aegean 20 (Ayasa)',  ding: 'D3',  notes: ['F#3','A3','C#4','D4','F#4','G#4','A4','C#5','D5','F#5','G#5','A5'], bottom: ['B2','E3','G#3','B3','E4','B4','E5'], mood: 'Utökad D-lydisk skala med 20 toner (12 på ovansidan + Ding, 7 bottentoner). Ljus, svävande och hoppfull, med F#-moll som mörkare färg och ett djupt B2 i botten.' },
  'd-kurd-9':      { name: 'D Kurd (9)',           ding: 'D3',  notes: ['A3','Bb3','C4','D4','E4','F4','G4','A4'], mood: 'Den klassiska nybörjarskalan: naturligt moll, fyllig, varm och mångsidig.' },
  'd-kurd-10':     { name: 'D Kurd (10)',          ding: 'D3',  notes: ['A3','Bb3','C4','D4','E4','F4','G4','A4','C5'], mood: 'D Kurd med en extra hög ton, mer utrymme för melodier.' },
  'd-amara':       { name: 'D Amara / Celtic Minor', ding: 'D3', notes: ['A3','C4','D4','E4','F4','G4','A4','C5'], mood: 'Öppen, mjuk och meditativ. Som Kurd men utan det låga B♭.' },
  'c-amara':       { name: 'C Amara',              ding: 'C3',  notes: ['G3','Bb3','C4','D4','Eb4','F4','G4','C5'], mood: 'Amara en ton lägre: djupare och lugnare.' },
  'e-kurd':        { name: 'E Kurd',               ding: 'E3',  notes: ['B3','C4','D4','E4','F#4','G4','A4','B4'], mood: 'Kurd i E, ljusare register.' },
  'f-low-pygmy':   { name: 'F Low Pygmy',          ding: 'F3',  notes: ['G3','Ab3','C4','Eb4','F4','G4','Ab4','C5'], mood: 'Pentatonisk känsla: djup, jordnära, lite afrikansk/indisk klang.' },
  'd-integral':    { name: 'D Integral',           ding: 'D3',  notes: ['A3','Bb3','C4','D4','E4','F4','A4'], mood: 'Avskalad och klar, inspirerad av PANArts Integral Hang.' },
  'e-equinox':     { name: 'E Equinox',            ding: 'E3',  notes: ['G3','B3','C4','D4','E4','F#4','G4','B4'], mood: 'Lugn, mörk och öppen moll.' },
  'e-la-sirena':   { name: 'E La Sirena',          ding: 'E3',  notes: ['G3','B3','C#4','D4','E4','F#4','G4','B4','E5'], mood: 'Dorisk: drömsk och romantisk, melankolisk men hoppfull.' },
  'd-hijaz':       { name: 'D Hijaz',              ding: 'D3',  notes: ['A3','C4','D4','Eb4','F#4','G4','A4','C5'], mood: 'Orientalisk, mellanöstern-känsla med det typiska stegen E♭–F#.' },
  'e-romanian-hijaz': { name: 'E Romanian Hijaz',  ding: 'E3',  notes: ['A3','B3','C4','D#4','E4','F#4','G4','B4'], mood: 'Exotisk "ökenkänsla", balkan och mellanöstern.' },
  'cs-mystic':     { name: 'C# Mystic',            ding: 'C#3', notes: ['G#3','A3','C#4','D#4','E4','G#4','B4'], mood: 'Mystisk och mörk, stort omfång.' },
  'cs-ysha-savita':{ name: 'C# Ysha Savita',       ding: 'C#3', notes: ['G#3','C4','C#4','D#4','F4','F#4','G#4','C5','C#5'], mood: 'Dur utan sext: glad, fräsch och energisk.' },
  'b-onoleo':      { name: 'B Onoleo',             ding: 'B2',  notes: ['F#3','G3','B3','D#4','E4','F#4','G4','B4','D#5'], mood: 'Drömsk och eterisk, passar ambient.' },
  'fs-akebono':    { name: 'F# Akebono',           ding: 'F#3', notes: ['B3','C#4','D4','F#4','G4','B4','C#5','D5'], mood: 'Japansk pentatonisk: djup, hypnotisk, österländsk.' },
  'c-aegean':      { name: 'C Aegean',             ding: 'C3',  notes: ['E3','G3','B3','C4','E4','F#4','G4','B4','C5'], mood: 'Lydisk dur: ljus, svävande och hoppfull.' }
};
