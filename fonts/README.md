# Fonts

## Gentium Plus

The font that shows the svaras of Mantra Svara correctly: it places every mark, also two marks on one letter (ā̂̂, р̣̌).

These are the four files of Gentium Plus 6.200 as SIL International published them, unchanged:

| File | Style |
|---|---|
| `GentiumPlus-Regular.ttf` | Regular |
| `GentiumPlus-Italic.ttf` | Italic |
| `GentiumPlus-Bold.ttf` | Bold |
| `GentiumPlus-BoldItalic.ttf` | Bold Italic |

To install them, open each file and click Install (Windows, macOS), or copy them to `~/.local/share/fonts` (Linux). Then choose Gentium Plus as the font in your editor.

The fonts are © SIL International and licensed under the [SIL Open Font License 1.1](OFL.txt); `FONTLOG.txt` is their change history. They come from [software.sil.org/gentium](https://software.sil.org/gentium/), where newer versions appear.

## Mantra Svara

Gentium Plus with one addition, for the note numbers of Sāma Veda gāna: a raised digit that follows a letter is drawn above that letter.

![The same text in Gentium Plus and in Mantra Svara](mantra-svara.png)

You type the number as before (`o*4`, `aa*20`), and the text stays o⁴ and ā²⁰. Only the font shows it differently, so the text can still be searched and copied, and any other font shows it as o⁴. Text without such numbers looks exactly as in Gentium Plus.

The files are `MantraSvara-Regular.ttf`, `MantraSvara-Italic.ttf`, `MantraSvara-Bold.ttf` and `MantraSvara-BoldItalic.ttf`. Install them like Gentium Plus and choose Mantra Svara as the font.

Good to know:

* Every raised digit after a letter goes above it, also in m² or x². Use Gentium Plus for text where you need those.
* The numbers take no room in the line. A number of three or four digits over a narrow letter runs into its neighbours.
* Text copied out of a PDF can get a space inside or before a number (ā² ⁰ for ā²⁰). The document itself keeps ā²⁰.
* The line that mantra books draw above some gāna syllables is not drawn.
* It was checked in LibreOffice and Chromium, not yet in Microsoft Word.

Mantra Svara is a changed version of Gentium Plus 6.200, under the same [SIL Open Font License 1.1](OFL.txt). The licence keeps the name Gentium for the original, so the changed font has a name of its own. The changes: digits for the numbers above letters and the rules that place them were added, and SIL's TypeTuner table was removed. `python3 extras/make-font.py fonts fonts` builds the four files from the Gentium Plus ones (needs fontTools).
