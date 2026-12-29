# Swedish language and writing rules for Hunspell and Aspell

Reviewed September 21, 2026. These 35 areas cover selected aspects of modern Swedish. They do not describe the entire grammar.

The machine readable catalogue is in `docs/swedish-rules.json`. Word and context examples are in `tests/swedish-rules.json`. Only word cases are scored in regression checks. Follow the [language policy](sprakpolicy.md).

## Rule catalogue

### R01. Three identical consonants in compounds

At a compound boundary, three identical consonants normally become two. A hyphen can clarify the boundary. Vowels and names need separate review.

Dictionary scope: `word`. Sources: <https://frageladan.isof.se/faqs/31080>.

### R02. Doubling m and lexical exceptions

A short stressed vowel can be followed by doubled m before a vowel ending. Distinguish words such as dam and damm by meaning.

Dictionary scope: `word`. Sources: <https://frageladan.isof.se/faqs/23280>.

### R03. Single n in forms ending in d or t

Forms such as hembränd and hembränt use one n, while hembränning retains two. Check compound boundaries separately.

Dictionary scope: `word`. Sources: <https://frageladan.isof.se/faqs/27957>.

### R04. Consonant doubling in derived verbs

Check the inflection family of derived verbs before changing doubled consonants.

Dictionary scope: `word`. Sources: <https://frageladan.isof.se/faqs/25353>.

### R05. Accents in base forms and inflections

Accent marks can change between the base form and inflected forms. Verify each lexical form.

Dictionary scope: `word`. Sources: <https://frageladan.isof.se/faqs/24207>, <https://frageladan.isof.se/faqs/22554>.

### R06. Linking s depends on the word

The linking s is partly lexical. Check established forms before adding or removing it.

Dictionary scope: `word`. Sources: <https://frageladan.isof.se/faqs/30843>, <https://frageladan.isof.se/faqs/20670>, <https://frageladan.isof.se/faqs/26172>.

### R07. Compound grouping changes the boundary

The grouping of a compound can change the linking form. Analyze its component words.

Dictionary scope: `word`. Sources: <https://frageladan.isof.se/faqs/24435>.

### R08. Linking vowels and changes to the first element

Linking vowels and changes to the first element depend on the established compound.

Dictionary scope: `word`. Sources: <https://frageladan.isof.se/faqs/31251>.

### R09. Hyphens in abbreviated compounds

Use a hyphen in compounds with abbreviations where the Swedish convention requires one.

Dictionary scope: `word`. Sources: <https://frageladan.isof.se/faqs/30528>.

### R10. Proper names and word formation

Proper names may retain forms that differ from ordinary word formation.

Dictionary scope: `word`. Sources: <https://frageladan.isof.se/faqs/29064>, <https://frageladan.isof.se/faqs/31227>.

### R11. Genitives and apostrophes

Swedish genitives generally use s without an apostrophe. Check names ending in s, x or z separately.

Dictionary scope: `word`. Sources: <https://frageladan.isof.se/faqs/20976>, <https://frageladan.isof.se/faqs/30687>.

### R12. Genitives and inflection of abbreviations

Check abbreviation inflection and the use of a colon in Swedish endings.

Dictionary scope: `word`. Sources: <https://frageladan.isof.se/faqs/23874>, <https://frageladan.isof.se/faqs/21420>.

### R13. Capitalization of initialisms

Capitalization depends on whether an abbreviation is an initialism or a word pronounced as a word.

Dictionary scope: `word`. Sources: <https://frageladan.isof.se/faqs/21420>.

### R14. Accepted joined and separate forms

Some expressions allow both joined and separate spellings. Preserve accepted variants.

Dictionary scope: `word`. Sources: <https://frageladan.isof.se/faqs/23289>.

### R15. Så här and såhär

Choose så här or såhär according to the construction and applicable source advice.

Dictionary scope: `word`. Sources: <https://frageladan.isof.se/faqs/27942>.

### R16. Compounds and ordinary phrases

Determine whether the expression is a compound or a phrase from its meaning.

Dictionary scope: `word`. Sources: <https://frageladan.isof.se/faqs/21159>.

### R17. Loanwords and Swedish plurals

Loanword plurals vary. Check Swedish dictionaries and accepted forms.

Dictionary scope: `word`. Sources: <https://frageladan.isof.se/faqs/21255>.

### R18. Numbers written as words

Use words for incidental numbers and digits for precise quantities or comparisons.

Dictionary scope: `word`. Sources: <https://frageladan.isof.se/faqs/27138>.

### R19. Countries, languages and nationalities

Swedish names of countries, languages and nationalities follow different capitalization conventions.

Dictionary scope: `context`. Sources: <https://frageladan.isof.se/faqs/29769>, <https://frageladan.isof.se/faqs/29850>.

### R20. Brand logos and names in prose

Brand logos may use stylized capitalization. Use the established name in running text.

Dictionary scope: `context`. Sources: <https://frageladan.isof.se/faqs/29223>.

### R21. Decimal commas

Use a decimal comma in Swedish prose. Preserve technical formats where required.

Dictionary scope: `context`. Sources: <https://frageladan.isof.se/faqs/21402>.

### R22. Grouping large numbers

Group large numbers consistently, using spaces where appropriate.

Dictionary scope: `context`. Sources: <https://frageladan.isof.se/faqs/30318>.

### R23. Percentages, units and nonbreaking spaces

Use a space before a percent sign and between a number and its unit. Prefer a nonbreaking space in typeset text.

Dictionary scope: `context`. Sources: <https://frageladan.isof.se/faqs/21726>.

### R24. Dashes in ranges and hyphens in words

Use an en dash for ranges in prose and a hyphen in compounds. Preserve literal identifiers.

Dictionary scope: `context`. Sources: <https://frageladan.isof.se/faqs/22053>, <https://frageladan.isof.se/faqs/26553>, <https://frageladan.isof.se/faqs/29229>.

### R25. Dates and numbers in words

Choose unambiguous dates. Number formatting depends on precision and context.

Dictionary scope: `context`. Sources: <https://www.isof.se/download/18.5409ff0518d54a4bbada3de/1706690111224/L%C3%A4rarhandledning-Snabba-skrivregler2.pdf>, <https://sprakochfolkminnen.diva-portal.org/smash/get/diva2:1136028/FULLTEXT02.pdf>.

### R26. Colons and semicolons

A colon can introduce an explanation or list. A semicolon can link related clauses or separate groups in a list.

Dictionary scope: `context`. Sources: <https://frageladan.isof.se/faqs/21288>.

### R27. Punctuation choices

Punctuation reflects the intended connection between clauses. Several choices may be acceptable.

Dictionary scope: `context`. Sources: <https://frageladan.isof.se/faqs/26862>.

### R28. Hyphenation and cohesive expressions

Hyphenation depends on word structure and typography. Check cohesive expressions in context.

Dictionary scope: `context`. Sources: <https://frageladan.isof.se/faqs/30765>, <https://frageladan.isof.se/faqs/31080>.

### R29. De, dem and dom

De and dem have different grammatical functions. Dom may suit informal text.

Dictionary scope: `word`. Sources: <https://www.isof.se/svenska-spraket/klarsprak/bulletinen-klarsprak/artiklar-klarsprak/2022-05-23-sprakfragan-hur-gor-vi-med--dom-->, <https://frageladan.isof.se/faqs/30873>.

### R30. Reflexive possessives

Choose sin, sitt or sina when the possessive refers back to the subject. Check the referent.

Dictionary scope: `context`. Sources: <https://frageladan.isof.se/faqs/30957>, <https://frageladan.isof.se/faqs/23373>, <https://frageladan.isof.se/faqs/27570>.

### R31. Agreement and meaning

Agreement can follow grammatical form or intended meaning. Review the sentence.

Dictionary scope: `context`. Sources: <https://frageladan.isof.se/faqs/20997>.

### R32. Subordinate clause word order

Subordinate clause word order and informal alternatives depend on the sentence and register.

Dictionary scope: `context`. Sources: <https://frageladan.isof.se/faqs/21486>.

### R33. Correct spelling with incorrect meaning

A correctly spelled word can have the wrong meaning. Compare it with the source.

Dictionary scope: `word`. Sources: <https://frageladan.isof.se/faqs/27078>.

### R34. Compounds with multiword first elements

Analyze the full first element before deciding how to join a compound.

Dictionary scope: `context`. Sources: <https://frageladan.isof.se/faqs/20742>.

### R35. Gender and inflection classes

Gender and inflection class are lexical properties. Verify them in a Swedish dictionary.

Dictionary scope: `word`. Sources: <https://sprakochfolkminnen.diva-portal.org/smash/get/diva2:1136028/FULLTEXT02.pdf>, <https://svenska.se/saol/?hv=xnr464207>.

## Implementation

Use word checks only for reviewed lexical forms. Context and style advice require human review. Keep positive and negative regression cases, and preserve accepted variants. The JSON catalogue retains the detailed Swedish explanations and source evidence.
