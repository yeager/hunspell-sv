# hunspell-sv 🇸🇪

## Svenska

hunspell-sv är en modern svensk ordlista för Hunspell. Den bygger på SFOL och
kompletteras med SALDO, Folkets lexikon, SAOL, etablerad IT-terminologi och
manuellt granskade svenska FOSS-översättningar.

## [Release 2026.12.29](https://github.com/yeager/hunspell-sv/releases/tag/v2026.12.29) · December 29, 2026

Add reviewed LibrePCB terms and Swedish electronics and 0 A.D. terminology to the dictionaries.

## [Utgåva 2026.12.22](https://github.com/yeager/hunspell-sv/releases/tag/v2026.12.22) · 22 december 2026

Efter 0 A.D.-granskningen lades `biom`, `britanner`, `britannerna`, `iberer`, `byfasen`, `landhandlare`, `karthagernas`, `karthagiskt` och `mästarspjutmän` till i båda ordlistorna. `biom` och dess plural beläggs av NE; övriga former kontrollerades mot den granskade 0 A.D.-terminologin.

## [Utgåva 2026.12.19](https://github.com/yeager/hunspell-sv/releases/tag/v2026.12.19) · 19 december 2026

Huvudordlistan innehåller **281 889 uppslag**. Den kompletterande ordlistan
har **169 685 uppslag** och egna böjningsregler. Ordlistorna överlappar.
Ett uppslag kan ge flera ordformer.

[Granskningen den 17 december](docs/granskning-20261217.md) omfattar
95 uppslag och [682 testade ordformer](tests/reviewed-forms-20261217.txt).
Exempel från 0 A.D. och GNU Parted är *produktionsköer*, *loopenheten*
och *startbara*.

När tre lika konsonanter möts i en sammansättning skriver man normalt två,
som i *dörregel* och *snabblänk*. Se [Språkrådets svar](https://frageladan.isof.se/faqs/31080)
och [projektets språkpolicy](docs/sprakpolicy.md).

### Installation och stavningsprov

Med [Debianförrådet](https://github.com/yeager/debian-repo) aktiverat kör du
`sudo apt install hunspell-sv`. På Fedora 44 använder du
[RPM-förrådet](https://github.com/yeager/rpm-repo) och `sudo dnf install hunspell-sv`.

Systempaketen installerar huvudordlistan i `/usr/share/hunspell/`.
Den kompletterande ordlistan finns i `/usr/share/doc/hunspell-sv/examples/`.
Använd den `.aff`-fil som hör till respektive `.dic`-fil.

Kör följande i projektkatalogen med Hunspell installerat.
Bara den avsiktliga felstavningen `snabbblänk` ska skrivas ut.

```bash
printf '%s\n' produktionsköer loopenheten startbara snabblänk snabbblänk | hunspell -p /dev/null -d ./sv_SE -l
```

### Python och PyPI

Installera ordlistans filer med pip:

```bash
python -m pip install hunspell-sv
```

Filerna placeras under Python-miljöns `share/hunspell`-katalog. Distribuera
dem från systemets paket eller kopiera `sv_SE.dic` och `sv_SE.aff` till
Hunspells systemkatalog när systeminstallation önskas. Paketet innehåller också
`sv_SE_expanded` som ett separat, kompletterande lexikon.

### Använd vid översättningsgranskning

En stavningsträff är en granskningssignal, inte ett automatiskt fel. Kontrollera
källtext, sammanhang, egennamn och terminologi med l10n-lint, svlang,
swedish-foss-terminology och swedish-tm innan text eller ordlista ändras. Lägg
inte till ord enbart för att de förekommer i en enskild katalog.

Hunspell avgör inte betydelse eller typografi. Följ även skrivpolicyn: ingen
komma omedelbart före `och`, svenska citattecken, `…`, mellanslag före `%`,
siffergruppering och tankstreck i talintervall. Prefix före `|` i Crowdin är
metadata och får inte visas i svensk måltext.

## English reference

Modern Swedish dictionary for Hunspell spell checking.

## Stats

| Metric | Value |
|--------|-------|
| **Dictionary entries** | 281 960 |
| **Expanded entries** | 169 763 |
| **Base** | SFOL 2.42 (Den Stora Fria Ordlistan) |
| **SALDO + Folkets Lexikon** | 18 052 words from Språkbanken |
| **SALDOM paradigm-mapped** | 17 684 words with affix flags |
| **TM-derived additions** | None are added automatically; each candidate requires review |
| **Added Datatermgruppen** | 50 IT/tech terms |
| **Added SAOL 15** | 43 new words (2026) |
| **Added proper nouns** | 335 curated software/brand/place names |
| **Added custom terms** | 541 distinct |
| **Added compound morphemes** | 47 for better compound support |
| **TM source** | [Reviewed translations](https://github.com/yeager/translations) |
| **License** | LGPL-3.0 |

## Sources

- **[SFOL 2.42](https://sfol.se/)** — The main Swedish open source dictionary by Göran Andersson (LGPL-3.0)
- **[SALDO](https://spraakbanken.gu.se/resurser/saldo)** — Språkbanken's Swedish Associative Thesaurus (18K words)
- **[SALDOM](https://spraakbanken.gu.se/resurser/saldom)** — SALDO morphology with paradigm-mapped affix flags (18K words)
- **[Folkets Lexikon](https://folkets-lexikon.csc.kth.se/)** — Swedish-English dictionary from KTH
- **[Datatermgruppen](https://www.datatermgruppen.se/)** — Official Swedish IT terminology
- **[SAOL 15](https://svenska.se/)** — Latest edition of the Swedish Academy's dictionary
- **[Swedish TM](https://github.com/yeager/swedish-tm)** — source texts and Swedish translations used to check candidate words in context.

## What's different from the standard sv_SE?

The standard `sv_SE.dic` shipping with most Linux distros and LibreOffice is from 2016–2017. This dictionary:

1. **Starts from SFOL 2.42** (2020) — 1 500+ more words than the distro version
2. **Adds SALDO + SALDOM** — 35 000+ words from Språkbanken with proper affix paradigms
3. **Uses translation memory as evidence** — frequency alone never adds a word
4. **Improves compound support** — better handling of Swedish compound words
5. **Includes modern terminology** — IT, social media, climate, and tech terms from SAOL 15

### Example words added

```
TM words:       lösenfras, meddelandekö, symlänk, filbläddrare, åsidosättning,
                fjärrvärd, trädvy, datakällobjekt, rasterkarta, vertexfärg,
                färgramp, proxyinställningar, ångringshistorik

SALDO/SALDOM:   Full morphological coverage with correct inflections for
                18 000+ additional Swedish words

Datatermgruppen: adressikon, bluffwebbplats, funktionalitet,
                gränssnittskomponent, spionprogram, tjock klient

SAOL 15:        incel, matfattigdom, menstrosa, prompta, tippningspunkt,
                influencer, klimatångest, digitalisering, kryptovaluta

Proper nouns:   Ubuntu, LibreOffice, systemd, Docker, Kubernetes,
                Stockholm, Göteborg, Microsoft, Google, PostgreSQL
```

## Installation

### Linux
```bash
sudo cp sv_SE.dic sv_SE.aff /usr/share/hunspell/
```

### macOS (Homebrew hunspell)
```bash
cp sv_SE.dic sv_SE.aff /opt/homebrew/share/hunspell/
```

### macOS (current user)
```bash
mkdir -p ~/Library/Spelling
cp sv_SE.dic sv_SE.aff ~/Library/Spelling/
```

### LibreOffice
Copy `sv_SE.dic` and `sv_SE.aff` to your LibreOffice dictionaries folder, or install via Extension Manager.

### Firefox / Thunderbird
Browser installation requires a separately packaged spellchecker extension.
`build.py` does not generate `.xpi` files.

## Building from source

The script extends the checked-in main dictionary. It does not download or
rebuild SFOL, SALDO, or the historical expanded dictionary from upstream sources.

```bash
# Normalize/copy the checked-in curated dictionary
python3 build.py --output sv_SE-built.dic

# Use a different input dictionary
python3 build.py --base sv_SE.dic --no-tm --output /tmp/sv_SE.dic

# Validate dictionary counts and build behavior
python3 -m unittest discover -s tests -v
```

The default input and output are `sv_SE.dic` next to the script, regardless of
working directory. Counts are recalculated, exact duplicate rows removed, and
existing spelling, case and affix flags preserved. Different flag sets for the
same spelling remain separate entries. `--tm-db` is rejected: translation
frequency is not evidence that a spelling is correct. Additions must be
individually checked against reliable Swedish sources and reviewed in context.

### Build requirements
- Python 3.9+ (standard library only)
- Hunspell for spelling checks

## Dictionary files

| File | Description |
|------|-------------|
| `sv_SE.dic` | Main dictionary (281 988 entries with affix flags) |
| `sv_SE.aff` | Affix rules file |
| `sv_SE_expanded.dic` | Historical supplementary dictionary (169 787 entries; still contains affix flags) |
| `sv_SE_expanded.aff` | Affix and compound rules for the supplementary dictionary |

## Review workflow

Use hunspell-sv as one stage in a Swedish localization review, together with
[l10n-lint](https://github.com/yeager/l10n-lint),
[svlang](https://github.com/yeager/svlang),
[swedish-foss-terminology](https://github.com/yeager/swedish-foss-terminology)
and [swedish-tm](https://github.com/yeager/swedish-tm). A reported word is a
review prompt: verify the source, context, terminology and proper names before
changing a translation or adding a dictionary entry. Do not add a word merely
because it occurs in one catalog. Add entries only after confirming the Swedish
spelling and intended meaning; catalog frequency alone does not establish correctness.

Hunspell does not decide punctuation, typography or meaning. Apply the shared
Swedish style policy separately: no comma immediately before `och`, Swedish
quotation marks, `…` for ellipsis, a space before `%`, appropriate digit
grouping and an en dash for numeric ranges. Crowdin context before `|` is
metadata and must not appear in the visible Swedish text.

## Contributing

Found a missing Swedish word? Open an issue or PR!

Use Språkrådet (Isof) as the primary authority for Swedish language and writing
rules; see the [language policy](docs/sprakpolicy.md) and
[reviewed rule catalogue](docs/svenska-regler.md). SAOL supplements individual
spelling and inflection entries, as recommended by Språkrådet. Accepted variants
must remain accepted, and context-dependent advice must not become blanket
spelling prohibitions. The test suite validates this metadata boundary;
interpreting the sources still requires review.

The best way to contribute:
1. Translate open source software to Swedish
2. Your translations feed into the [Translation Memory](https://github.com/yeager/swedish-tm)
3. Candidate words are checked against Swedish language sources and reviewed
   before they are added to the curated dictionary

## Related projects

- **[swedish-tm](https://github.com/yeager/swedish-tm)** — Swedish translation memories in TMX and PO
- **[swedish-foss-terminology](https://github.com/yeager/swedish-foss-terminology)** — Swedish term pairs and project glossaries
- **[TR Quality Dashboard](https://danielnylander.se/sv-quality/)** — Live translation quality metrics

## License

LGPL-3.0 — same as SFOL/DSSO upstream.
