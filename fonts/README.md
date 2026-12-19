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
