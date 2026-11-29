# Allt om handpan

En svensk, komplett kunskapsbank om handpan: historia, instrumentet, skalor (med spelbar virtuell handpan), gratis grundkurs, övningar, kurser, YouTube-kanaler, artister, tillverkare, köpguide, skötsel, gemenskap, ordlista och FAQ.

Live: https://marcuzo-hue.github.io/handpan/

## Uppdatera sidan

Innehållet ligger i `src/*.html` (med en kort front matter överst). Bygg om med:

```
python3 tools/build.py
```

Det skapar de färdiga sidorna i roten, plus `sitemap.xml` och `robots.txt`. Ikoner och delningsbild genereras med `python3 tools/make_images.py` (kräver Pillow).
