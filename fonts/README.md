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

Gentium Plus with two additions for Sāma Veda gāna, as mantra books print it:

* a raised digit that follows a letter is drawn above that letter: the note number;
* the letters between ˹ and ˺ get a line above them, and the two marks are not shown.

![The same text in Gentium Plus and in Mantra Svara](mantra-svara.png)

You type as before: `o*4` and `aa*20` for the numbers, `*(` before the first letter under the line and `*)` after the last. The text stays o⁴, ā²⁰ and to˹yā˺2i. Only the font shows it differently, so the text can still be searched and copied, and any other font shows it as typed. Text without numbers and lines looks exactly as in Gentium Plus.

The files are `MantraSvara-Regular.ttf`, `MantraSvara-Italic.ttf`, `MantraSvara-Bold.ttf` and `MantraSvara-BoldItalic.ttf`. Install them like Gentium Plus and choose Mantra Svara as the font.

Good to know:

* Every raised digit after a letter goes above it, also in m² or x². Use Gentium Plus for text where you need those.
* The numbers take no room in the line. A number of three or four digits over a narrow letter runs into its neighbours.
* The line is drawn within one stretch of text in one script and one style. It stops where bold or italic begins and where the text wraps to the next line, and it does not start if ˹ comes right after text in another script. A mark that lost its line stays visible.
* A ˹ without ˺ gives a line that runs on to the end of the text line.
* In justified text the line has a small gap at each stretched space.
* Text copied out of a PDF can get a space inside or before a number (ā² ⁰ for ā²⁰). The document itself keeps ā²⁰.
* It was checked in LibreOffice and Chromium, not yet in Microsoft Word.

Mantra Svara is a changed version of Gentium Plus 6.200, under the same [SIL Open Font License 1.1](OFL.txt). The licence keeps the name Gentium for the original, so the changed font has a name of its own. The changes: glyphs for the numbers above letters and for the line, and the rules that place them, were added; kerning now skips these new glyphs; SIL's TypeTuner table was removed. `python3 extras/make-font.py fonts fonts` builds the four files from the Gentium Plus ones (needs fontTools).

## Mantra Svara Devanagari and Mantra Svara Bengali

The fonts for the Hindi and Bengali keyboards. These keyboards type the svara marks of the transliteration after Devanagari and Bengali letters: a circumflex for udātta, a caron for anudātta, a vertical line for pracaya, and for a kampa digit a line below and a vertical line above. No font of these scripts has those marks, and a program draws a letter and its marks with one font, so in any other font the mark shows as an empty box or lands on its letter in the wrong place. That goes for Mantra Svara too: it has no Devanagari or Bengali letters.

![The same text in Noto Serif Devanagari, in the two fonts and in transliteration](mantra-svara-indic.png)

They are Noto Serif Devanagari 2.006 and Noto Serif Bengali 3.000 with four marks added: U+0302, U+030C, U+030D and U+0331. The marks are drawn as in Gentium Plus, so they look as they do in the transliteration.

* The marks above stand over the letter where Noto puts the Vedic udātta, at one height for the whole line, clear of the vowel signs. The second of two marks (dīrgha-udātta, atinīca) stands on the first.
* After visarga, and after the Bengali anusvāra, the mark goes to the letter before it, as in nâḥ. The keyboards put the svara after these signs whichever you type first.
* Text without these marks looks exactly as in the Noto fonts.
* They were checked in Chromium on Linux, not yet in LibreOffice, Microsoft Word or on macOS.

The files are `MantraSvaraDevanagari-Regular.ttf`, `MantraSvaraDevanagari-Bold.ttf`, `MantraSvaraBengali-Regular.ttf` and `MantraSvaraBengali-Bold.ttf`. The keyboard package contains them and Keyman installs them with the keyboards. To install them yourself, do as with Gentium Plus. Then choose Mantra Svara Devanagari or Mantra Svara Bengali as the font.

They are changed versions of Noto Serif Devanagari and Noto Serif Bengali, © The Noto Project Authors, with marks from Gentium Plus, © SIL International, under the same SIL Open Font License 1.1; each font file carries its copyright lines. Noto is a trademark of Google and the licence keeps the name Gentium for the original, so the fonts have a name of their own. `python3 extras/make-indic-font.py /usr/share/fonts/noto fonts fonts` builds the four files from `NotoSerifDevanagari-*.ttf` and `NotoSerifBengali-*.ttf` in the first folder and the Gentium Plus files in the second (needs fontTools).
