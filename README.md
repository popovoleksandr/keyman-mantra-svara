# Mantra Svara

[![Build](https://github.com/popovoleksandr/keyman-mantra-svara/actions/workflows/build.yml/badge.svg)](https://github.com/popovoleksandr/keyman-mantra-svara/actions/workflows/build.yml)

Three [Keyman](https://keyman.com) keyboards for Sanskrit transliteration with the svara marks used in Vedic mantra books, in Latin and Cyrillic (Russian and Ukrainian), in one package:

| Keyboard | ID | Letters |
|---|---|---|
| Latin | `mantra_svara` | IAST |
| Russian | `mantra_svara_ru` | а̄ ӣ ӯ р̣ м̇ х̣ н̇ н̃ н̣ т̣ д̣ ш́ ш̣ ш |
| Ukrainian | `mantra_svara_uk` | а̄ і̄ ӯ р̣ м̇ х̣ н̇ н̃ н̣ т̣ д̣ ш́ ш̣ ш ґ |

**[Download mantra_svara.kmp](https://github.com/popovoleksandr/keyman-mantra-svara/releases/latest/download/mantra_svara.kmp)** · Manuals: [English](https://htmlpreview.github.io/?https://github.com/popovoleksandr/keyman-mantra-svara/blob/main/source/welcome.htm), [Русский](https://htmlpreview.github.io/?https://github.com/popovoleksandr/keyman-mantra-svara/blob/main/source/welcome_ru.htm), [Українська](https://htmlpreview.github.io/?https://github.com/popovoleksandr/keyman-mantra-svara/blob/main/source/welcome_uk.htm)

In Obsidian, install the [Mantra Svara plugin](https://github.com/popovoleksandr/obsidian-mantra-svara-plugin), select a verse, then right-click and choose **Format → Mantra**. The plugin applies the bundled font to that verse and lets you adjust its size independently.

## Typing

Type the letter, then the svara key:

| Svara | Keys | Result | Unicode |
|---|---|---|---|
| udātta | `a/` | â | U+0302 |
| dīrgha-udātta | `aa//` | ā̂̂ | U+0302 U+0302 |
| anudātta | `a\` | ǎ | U+030C |
| atinīca | `a\\` | ǎ̌ | U+030C U+030C |
| pracaya (short vowels) | `a!` | a̍ | U+030D |
| kampa | `1\` `3\` | 1̱̍ 3̱̍ | U+0331 U+030D |

For example, the beginning of Ṛg Veda 1.89.6:

    OM sva\sti na\ indro// v.r\ddha`sra!vaa.h | sva\sti na/.h puu\.saa vi\`svave//daa.h |

> ॐ svǎsti nǎ indrô̂ vṛ̌ddhaśra̍vāḥ । svǎsti nâḥ pū̌ṣā vǐśvavê̂dāḥ ।

The note numbers of Sāma Veda gāna are typed after the letter, with a star: `o*4` gives o⁴, `aa*20` gives ā²⁰.

The line that mantra books draw above several gāna syllables is typed as `*(` before its first letter and `*)` after its last: `to*(yaa*)2i` gives to˹yā˺2i.

The [Mantra Svara font](#font) draws the numbers above their letters and the line above the letters between ˹ and ˺.

The `/`, `*` and digit keys of the numeric keypad work the same as the main keys.

The transliteration rules follow the "Transliteration [US]" keyboard of [The Heidelberg Input Solution](https://keyman.com/keyboards/heidelberginputsolution). The svara set follows the appendix "Vedic Pronunciation & Intonation" of *Vaiṣṇava Sūkta Mañjarī* (Bhaktivedānta Academy).

The typing rules are the same on all three keyboards: `.s` and `.ш`, `` `m `` and `` `м ``, `a/` and `а/`. The exceptions are signs that the Cyrillic layouts have no key for (`|`, `^^`, `<<`), the order of quotation marks, and the extra letters ё and ґ. The full key lists are in the manuals.

## Install

### Windows, macOS, Linux

1. Install [Keyman](https://keyman.com/downloads/).
2. Download [mantra_svara.kmp](https://github.com/popovoleksandr/keyman-mantra-svara/releases/latest/download/mantra_svara.kmp) and open it. On Linux, open it from `km-config`.
3. Switch keyboards: left Alt + Shift on Windows, the Input menu on macOS, Super + Space on most Linux desktops.

### Omarchy

    git clone https://github.com/popovoleksandr/keyman-mantra-svara.git
    keyman-mantra-svara/linux/install-omarchy.sh

Omarchy types through fcitx5, so the script builds the [fcitx5-keyman](https://github.com/fcitx/fcitx5-keyman) module from `linux/fcitx5-keyman` (it asks for your password to install it), copies the keyboards to `~/.local/share/keyman` and adds them to the Super + I switcher. The bar shows ॐLA, ॐRU or ॐUK. IBus and the AUR package `keyman` are not needed.

To manage Keyman keyboards in a window, as on Windows, build Keyman Configuration for fcitx5:

    cd keyman-mantra-svara/linux/keyman-config && makepkg -si

It is Keyman's own `km-config` with a [patch](linux/keyman-config/fcitx5.patch). It installs, downloads and removes keyboards, and a checkbox switches each one on or off in fcitx5. Open **Keyman Configuration** from the launcher, or open a `.kmp` file.

`engine.patch` fixes the module where typed text came out wrong: in terminals (`iī` for ī), in Chromium (double svaras and Cyrillic), with Caps Lock, with Backspace after a svara, and with the numeric keypad.

### Font

The svaras are ordinary Unicode characters, but many fonts lack them or put double marks side by side. Use **Gentium Plus**, which places all of them correctly:

| System | How to install it |
|---|---|
| Windows, macOS | Download it from [software.sil.org/gentium](https://software.sil.org/gentium/download/), unzip, open the `.ttf` files and click Install |
| Arch, Omarchy | `sudo pacman -S ttf-gentium-plus` |
| Debian, Ubuntu | `sudo apt install fonts-sil-gentiumplus` |

The four font files are also in the [`fonts`](fonts) folder of this repository.

For Sāma Veda gāna the same folder has **Mantra Svara**: Gentium Plus that draws a note number above its letter instead of after it, and a line above the letters between ˹ and ˺. The text itself stays o⁴ and to˹yā˺2i. [`fonts/README.md`](fonts/README.md) shows it and tells what to expect.

Then choose Gentium Plus as the font in your editor. [Charis SIL](https://software.sil.org/charis/) works too. Fonts made for plain IAST usually do not: they have ā and ṛ, but no ā̂ or ṛ̌. Old fonts with their own encoding, such as Balaram, do not work at all.

## Known limits

* There is no touch layout for phones yet.
* The note numbers of Sāma Veda gāna come out after the letter (o⁴), not above it, and the line above gāna syllables comes out as ˹ and ˺ around them: Unicode has combining digits for Devanagari and Grantha, but not for Latin or Cyrillic. The Mantra Svara font draws both as mantra books print them, with [limits of its own](fonts/README.md#mantra-svara).
* On the Latin keyboard, letters with a precomposed form (â, ǎ, ā, ṛ and so on) are output precomposed (NFC). The exception is n with caron, which stays n + U+030C.

## Build

Open `mantra_svara.kpj` in Keyman Developer, or run:

    npm install -g @keymanapp/kmc
    kmc build mantra_svara.kpj

The installable package is `build/mantra_svara.kmp`. GitHub Actions builds it on every push and runs the checks in `tests/`, including one that types the same keys on all three keyboards and compares the results (`python3 tests/test_same_rules.py --all` checks every combination). A tag such as `v1.3.0` also publishes a release.

After changing a manual (`source/welcome*.htm`), run `python3 extras/make-help.py` to update the pages for help.keyman.com.

`python3 extras/make-font.py fonts fonts` builds the Mantra Svara fonts from the Gentium Plus ones (needs fontTools).

## Author

Oleksandr Popov (Ananta Rāma dāsa)

## License

[MIT](LICENSE.md). The exception is `linux/fcitx5-keyman`, which changes the GPL module fcitx5-keyman and is [GPL-2.0-or-later](linux/fcitx5-keyman/LICENSE), like the module itself. `linux/keyman-config` changes Keyman Configuration by SIL Global, which is MIT too. The fonts in `fonts` are under the [SIL Open Font License](fonts/OFL.txt): Gentium Plus by SIL International, and Mantra Svara, which is Gentium Plus with changes.
