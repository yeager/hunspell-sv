# Svenska sammansättningar den 16 december 2026

Underlag finns i [Transifex-granskningarna](https://github.com/yeager/translations/tree/6f7137701a8dee3f067daa135d273346d094cea0/Transifex), bland annat Veyon, Nextcloud och qBittorrent. Ord i löptext har också förts tillbaka till grundform. Se de 57 uppslagen under rubriken Svenska sammansättningar i reviewed-custom-terms.txt.

[Språkrådets övningar till Snabba skrivregler, kapitel 3, avsnitt 1–2](https://www.isof.se/download/18.489e1f88197a1dc214d42be3/1750856858716/%C3%96vningar_S%C3%A4tta_ihop_ord2025.pdf) kontrollerades den 16 december 2026. Vi tillämpar principerna för sammanskrivning och foge-s. De enskilda fackorden är projektets bedömning. Böjningarna följer efterleden i den svenska ordlistan. Exempel är loggfilskataloger, övervakningsvyer och sändbuffertar. Ord på lås får inget extra genitiv-s i grundform.

Inga nya generella stavningsförbud införs. Produktnamn, kodidentifierare och oöversatta engelska ord har lämnats utanför urvalet.

## Tidigare granskningar

Äldre testfall för Godot, MuseScore och ljudprogram pekade på ord som delvis bara fanns i den kompletterande ordlistan. Huvudordlistan har fått bland annat rotnod, bildark, hörnpunktsfärg, tabulaturnotrad, uppåtknapp och nedåtknapp med böjningar. Äldre projektspecifika testfall för bland annat namn, skriftsystem och instrument finns kvar i tests/expanded-project-words.txt och provas mot sv_SE_expanded. Namndelar som Music och Remote ska inte ensamma godkännas som svenska ord i huvudordlistan.

[Språkrådets svar om tre lika konsonanter](https://frageladan.isof.se/faqs/31080) kontrollerades den 16 december 2026. Huvudregeln ger fjärresurs med två r. Det äldre projektundantaget är borttaget. På samma sätt ger dörr och regel formen dörregel. Om gränsen blir svårläst kan man använda bindestreck enligt [Språkrådets svar om bindestreck](https://frageladan.isof.se/faqs/30528). Vidare har [rådet om foge-s](https://frageladan.isof.se/faqs/30843) kontrollerats den 16 december 2026. Två s vid ordledsgränsen kan behövas. I ordet tidningssida följs foge-s av det s som inleder sida. Regeln för tre lika konsonanter är inte ett råd att korta vokaler, namn eller koder.

## Ytterligare 71 fackord

[Beläggen](ordbelagg-20261216.tsv) anger en förekommande form och fil i swedish-tm vid revision e9b6591d. De har valts efter granskning av grundform och böjningsmönster. Ordens frekvens avgör inte om de godtas. Regressionstestet prövar 1 125 former av sammanlagt 157 uppslag i båda ordböckerna.

## Ord från projektordlistorna

Ytterligare 29 uppslag kopplar ordlistorna till de granskade enordsöversättningarna. Exempel är basrasterlager, notradsmellanrum och speltekniksanvisning. Några ord fanns redan i den ena ordboken eller hade ofullständig böjning. Granskningen gäller svenska målformer i [översättningsunderlaget](https://github.com/yeager/translations/tree/6f7137701a8dee3f067daa135d273346d094cea0/Transifex) för den 12–16 december.

## Snabblänk

Vid prov med en extra bokstav i dubbeltecknade ord godtog båda ordböckerna felstavningen *snabbblänk*. Den är nu markerad med Hunspells förbudsflagga procenttecken enligt [regeln om tre lika konsonanter](https://frageladan.isof.se/faqs/31080). Testet täcker också de åtta formerna av *snabblänk* med och utan genitiv-s.
