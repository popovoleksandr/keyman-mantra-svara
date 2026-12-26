# Mantra Svara

[![Build](https://github.com/popovoleksandr/keyman-mantra-svara/actions/workflows/build.yml/badge.svg)](https://github.com/popovoleksandr/keyman-mantra-svara/actions/workflows/build.yml)

Five [Keyman](https://keyman.com) keyboards for Sanskrit with the svara marks used in Vedic mantra books, in one package: three for transliteration, in Latin and Cyrillic (Russian and Ukrainian), and two for Devanagari and Bengali script.

| Keyboard | ID | Letters |
|---|---|---|
| Latin | `mantra_svara` | IAST |
| Russian | `mantra_svara_ru` | а̄ ӣ ӯ р̣ м̇ х̣ н̇ н̃ н̣ т̣ д̣ ш́ ш̣ ш |
| Ukrainian | `mantra_svara_uk` | а̄ і̄ ӯ р̣ м̇ х̣ н̇ н̃ н̣ т̣ д̣ ш́ ш̣ ш ґ |
| Hindi | `mantra_svara_hi` | Devanagari |
| Bengali | `mantra_svara_bn` | Bengali script |

**[Download mantra_svara.kmp](https://github.com/popovoleksandr/keyman-mantra-svara/releases/latest/download/mantra_svara.kmp)** · Manuals: [English](https://htmlpreview.github.io/?https://github.com/popovoleksandr/keyman-mantra-svara/blob/main/source/welcome.htm), [Русский](https://htmlpreview.github.io/?https://github.com/popovoleksandr/keyman-mantra-svara/blob/main/source/welcome_ru.htm), [Українська](https://htmlpreview.github.io/?https://github.com/popovoleksandr/keyman-mantra-svara/blob/main/source/welcome_uk.htm), [हिन्दी](https://htmlpreview.github.io/?https://github.com/popovoleksandr/keyman-mantra-svara/blob/main/source/welcome_hi.htm), [বাংলা](https://htmlpreview.github.io/?https://github.com/popovoleksandr/keyman-mantra-svara/blob/main/source/welcome_bn.htm)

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

The typing rules are the same on the three transliteration keyboards: `.s` and `.ш`, `` `m `` and `` `м ``, `a/` and `а/`. The exceptions are signs that the Cyrillic layouts have no key for (`|`, `^^`, `<<`), the order of quotation marks, and the extra letters ё and ґ. The full key lists are in the manuals.

### Hindi and Bengali

The Hindi and Bengali keyboards are typed with the keys of the Latin keyboard, on the English (QWERTY) layout, and write the script itself. A consonant comes with a virama until its vowel is typed: `k` gives क्, `ka` gives क, `kaa` gives का.

The svara keys are the same and so are the marks: the keyboards put the marks of the transliteration after the Devanagari or Bengali syllable.

| Svara | Keys | Mark | Unicode |
|---|---|---|---|
| udātta | `ka/` | as in kâ | U+0302 |
| dīrgha-udātta | `kaa//` | as in kā̂̂ | U+0302 U+0302 |
| anudātta | `ka\` | as in kǎ | U+030C |
| atinīca | `ka\\` | as in kǎ̌ | U+030C U+030C |
| pracaya (short vowels) | `ka!` | as in ka̍ | U+030D |
| kampa | `1\` `3\` | as in 1̱̍ 3̱̍ | U+0331 U+030D, after the digit of the script |

Ordinary Devanagari and Bengali fonts do not have these marks. The package comes with two fonts that do, **Mantra Svara Devanagari** and **Mantra Svara Bengali**. The keys of the example above give this, here in Noto Serif Devanagari, in the two fonts and in transliteration:

![The example in Noto Serif Devanagari, Mantra Svara Devanagari, Mantra Svara Bengali and Mantra Svara](fonts/mantra-svara-indic.png)

A gāna note number is a combining digit above the letter in Devanagari (ओ꣤) and a raised digit in Bengali (ও⁴). The digit keys type the digits of the script; right Alt with a digit types 1 2 3. On the Bengali keyboard `t` without a vowel gives ৎ, which turns into ত before a vowel and in its conjuncts.

## Install

### Windows, macOS, Linux

1. Install [Keyman](https://keyman.com/downloads/).
2. Download [mantra_svara.kmp](https://github.com/popovoleksandr/keyman-mantra-svara/releases/latest/download/mantra_svara.kmp) and open it. On Linux, open it from `km-config`.
3. Switch keyboards: left Alt + Shift on Windows, the Input menu on macOS, Super + Space on most Linux desktops.

### Android, iPhone, iPad

1. Install Keyman for [Android](https://keyman.com/android) or for [iPhone and iPad](https://keyman.com/iphone-and-ipad).
2. Download [mantra_svara.kmp](https://github.com/popovoleksandr/keyman-mantra-svara/releases/latest/download/mantra_svara.kmp) on the device and open it with Keyman. Or open the settings of Keyman and choose **Install Keyboard or Dictionary** (Android) or **Install From File** (iPhone, iPad).
3. To type in other apps, make Keyman a keyboard of the system. Android: in the Keyman menu choose **Get Started → Enable Keyman as system-wide keyboard**. iPhone, iPad: **Settings → General → Keyboard → Keyboards → Add New Keyboard → Keyman**, then switch on **Allow Full Access**.
4. Switch keyboards with the globe key; hold it for the list.

The typing rules are the same as on a desktop keyboard; only the keys are placed differently. The letters are where a phone has them. Above them is a row of signs: `` ` `` `~` `_` `'` `-` `+`, the daṇḍa and the three svara keys, marked ◌̂ ◌̌ ◌̍. The `123` key opens the digits and the other signs, and the key above `abc` there opens the accents of right Alt. Shift is for one letter; on the transliteration keyboards, tap it twice for capitals only. ъ is under ь on the Russian keyboard and ґ under г on the Ukrainian one: hold the key.

### Omarchy

    git clone https://github.com/popovoleksandr/keyman-mantra-svara.git
    keyman-mantra-svara/linux/install-omarchy.sh

Omarchy types through fcitx5, so the script builds the [fcitx5-keyman](https://github.com/fcitx/fcitx5-keyman) module from `linux/fcitx5-keyman` (it asks for your password to install it), copies the keyboards to `~/.local/share/keyman` and adds them to the Super + I switcher. The bar shows ॐLA, ॐRU, ॐUK, ॐHI or ॐBN. IBus and the AUR package `keyman` are not needed.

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

For the Hindi and Bengali keyboards use **Mantra Svara Devanagari** and **Mantra Svara Bengali**: Noto Serif Devanagari and Noto Serif Bengali with the svara marks of the transliteration added. They are in the package and Keyman installs them with the keyboards; the files are in the [`fonts`](fonts) folder too. No other font will do, not even Mantra Svara, which has no Devanagari or Bengali letters: the mark shows as an empty box or lands on its letter in the wrong place. [`fonts/README.md`](fonts/README.md#mantra-svara-devanagari-and-mantra-svara-bengali) tells more.

On a phone the app you type in chooses the font. The Keyman app itself shows the Hindi and Bengali keyboards in the fonts of the package, and Keyman for iPhone and iPad offers to install these fonts for the other apps.

## Known limits

* The touch layouts for phones and tablets were checked in Keyman's web engine with an emulated phone and tablet, not yet in the Keyman apps on a device.
* On a phone the text shows in the font of the app you type in. How the fonts of Android and iOS stack double svaras was not checked. On Android there is no way to add the Mantra Svara Devanagari and Mantra Svara Bengali fonts to other apps, so there the svara marks of the Hindi and Bengali keyboards do not show in their places.
* The note numbers of Sāma Veda gāna come out after the letter (o⁴), not above it, and the line above gāna syllables comes out as ˹ and ˺ around them: Unicode has combining digits for Devanagari and Grantha, but not for Latin or Cyrillic. The Mantra Svara font draws both as mantra books print them, with [limits of its own](fonts/README.md#mantra-svara).
* The svara marks on Devanagari and Bengali letters show only in the Mantra Svara Devanagari and Mantra Svara Bengali fonts. Someone who reads your text without these fonts, on a web page or in a message, does not see the marks in their places. The fonts were checked in Chromium on Linux, not yet in Microsoft Word or on macOS.
* Bengali fonts have no combining digits, so the Bengali keyboard writes gāna note numbers as raised digits after the letter.
* On the Latin keyboard, letters with a precomposed form (â, ǎ, ā, ṛ and so on) are output precomposed (NFC). The exception is n with caron, which stays n + U+030C.

## Build

Open `mantra_svara.kpj` in Keyman Developer, or run:

    npm install -g @keymanapp/kmc
    kmc build mantra_svara.kpj

The installable package is `build/mantra_svara.kmp`. GitHub Actions builds it on every push and runs the checks in `tests/`, including one that types the same keys on all three keyboards and compares the results (`python3 tests/test_same_rules.py --all` checks every combination). `tests/test_same_rules_indic.py` does the same for the Hindi and Bengali keyboards. A tag such as `v1.3.0` also publishes a release.

After changing a manual (`source/welcome*.htm`), run `python3 extras/make-help.py` to update the pages for help.keyman.com.

The touch layouts for phones and tablets (`source/*.keyman-touch-layout`) are written by `python3 extras/make-touch.py` from one plan for the five keyboards, with the key caps of the on-screen keyboards (`source/*.kvks`). Change the plan, not the files. Each key sends the key code and modifiers of a desktop key, so the rules in the `.kmn` files stay the only typing rules; `tests/test_touch.py` checks that each touch layout has exactly the keys of its on-screen keyboard.

`python3 extras/make-font.py fonts fonts` builds the Mantra Svara fonts from the Gentium Plus ones, and `python3 extras/make-indic-font.py /usr/share/fonts/noto fonts fonts` builds Mantra Svara Devanagari and Mantra Svara Bengali from the Noto Serif fonts of these scripts (both need fontTools).

## Author

Oleksandr Popov (Ananta Rāma dāsa)

## License

[MIT](LICENSE.md). The exception is `linux/fcitx5-keyman`, which changes the GPL module fcitx5-keyman and is [GPL-2.0-or-later](linux/fcitx5-keyman/LICENSE), like the module itself. `linux/keyman-config` changes Keyman Configuration by SIL Global, which is MIT too. The fonts in `fonts` are under the [SIL Open Font License](fonts/OFL.txt): Gentium Plus by SIL International; Mantra Svara, which is Gentium Plus with changes; and Mantra Svara Devanagari and Mantra Svara Bengali, which are Noto Serif Devanagari and Noto Serif Bengali by the Noto Project Authors with changes.
