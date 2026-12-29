# Språkrådet as the language authority

Use Språkrådet at Isof as the primary source for Swedish language and writing
rules. This policy applies to dictionary changes, rule data, suggestions and tests.

## Sources and review

- Check new and changed rules against [Frågelådan](https://frageladan.isof.se/),
  *Svenska skrivregler*, *Snabba skrivregler* or
  [Myndigheternas skrivregler](https://www.isof.se/utforska/vagledningar/myndigheternas-skrivregler).
  Check the date and text type.
- Record the direct source, section and review date. Distinguish source examples
  from project examples. Do not copy entire publications into rule data.
- Resolve differing advice by considering context and date. Document uncertainty
  when evidence is unclear. Use SAOL for individual spellings, gender and
  inflection. Keep accepted variants.
- Translation frequency alone does not establish correctness.

## Implementation

`docs/swedish-rules.json` contains the reviewed rules. The `dictionary_scope`
field distinguishes word checks from advice requiring context.
`lexical-corrections.json` contains reviewed word forms only. Context cases
must not have `expected_accept` and are excluded from spelling scores.

Run `python3 tools/check_language_policy.py` from the repository root to
check references and scope offline. Read the sources when changing a rule
because the script cannot determine whether a source is current or correctly
interpreted.

## Numbers

R25 follows contextual advice. Spell out low numbers when quantity is incidental.
Use digits for precise measurements and comparable counts. There is no universal
cutoff at nine, ten or twelve.
