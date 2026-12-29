# KDE Swedish spelling review — 2026-12-29

The KDE Swedish audit at revision `9e5d589d7e7610a6e455b98308c5fa066048b8fc`
identified missing compounds. Seven nouns were reviewed and their ordinary
inflections were checked against both dictionaries. The list is deliberately
limited to words with a clear meaning and spelling.

| Headword | Evidence |
| --- | --- |
| garnlängd | [Rito, Swedish yarn terminology](https://rito.se/content/423-hvad-betyder-lobelaengde) |
| histogramutsträckning | [GIMP Swedish manual](https://docs.gimp.org/3.2/sv/gimp-layer-equalize.html) |
| framåtsökning | [Kile Swedish project description](https://apps.kde.org/sv/kile/) |
| bakgrundskö | [digiKam Swedish catalog](https://invent.kde.org/localization/l10n-sv/-/blob/9e5d589d7e7610a6e455b98308c5fa066048b8fc/trunk5/messages/digikam-doc/docs_digikam_org_right_sidebar___captions_view.po) |
| editorfönster | [Swedish product documentation](https://www.scandinavianphoto.se/rode/rodecaster-duo-mini-1059710) |
| målunderkatalog | [Gwenview Swedish catalog](https://invent.kde.org/localization/l10n-sv/-/blob/9e5d589d7e7610a6e455b98308c5fa066048b8fc/stable6/messages/gwenview/gwenview.po) |
| lådstorlek | [Swedish manufacturer documentation](https://www.hellermanntyton.se/binaries/content/assets/local-pdf-files/se/se_pi_enycase-my-box.pdf) |

[Språkrådet's guidance on compounds](https://frageladan.isof.se/faqs/30843)
explains common linking patterns and exceptions. The inflections here are
applications to the reviewed nouns. The KDE catalog evidence is not treated
as a spelling authority by itself.

The KDE misspelling `akivitetsinställningarna` was excluded. The wording
`podradiosändning` and `körinitieringsfel` was also excluded pending clearer
support. No other translation-memory words were imported automatically.

Regression forms are in `tests/reviewed-forms-20261229-kde.txt`.
