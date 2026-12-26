#!/usr/bin/env python3
"""Export the single GitHub project as Keyman Cloud source projects."""
import argparse
from pathlib import Path
import re
from shutil import copyfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'source'
HOME = 'https://github.com/popovoleksandr/keyman-mantra-svara'
BUNDLE = 'mantra_svara_all'
# Each manual gives the local layout first, followed by the companion layouts.
LAYOUTS = {
    'mantra_svara': (
        'en', 'welcome.htm',
        'Type Sanskrit in Latin script (IAST) with Vedic pitch marks and Sāma Veda notation.',
        r'Use <kbd>/</kbd> next to the right Shift key and <kbd>\</kbd> above Enter. '
        'Press Shift + 1 for <kbd>!</kbd>. The numeric keypad also supports /, * and the digits.',
    ),
    'mantra_svara_ru': (
        'ru', 'welcome_ru.htm',
        'Type Sanskrit transliteration with Vedic pitch marks and Sāma Veda notation on a Russian Cyrillic layout.',
        r'Клавиша над Enter даёт <kbd>\</kbd> без Shift и <kbd>/</kbd> с Shift. '
        'Для <kbd>!</kbd> нажмите Shift + 1. На цифровом блоке тоже работают /, * и цифры.',
    ),
    'mantra_svara_uk': (
        'uk', 'welcome_uk.htm',
        'Type Sanskrit transliteration with Vedic pitch marks and Sāma Veda notation on a Ukrainian Cyrillic layout.',
        r'Клавіша над Enter дає <kbd>\</kbd> без Shift і <kbd>/</kbd> із Shift. '
        'Для <kbd>!</kbd> натисніть Shift + 1. На цифровому блоці теж працюють /, * і цифри.',
    ),
    'mantra_svara_hi': (
        'hi', 'welcome_hi.htm',
        'Type Sanskrit in Devanagari with Vedic pitch marks and Sāma Veda notation, using the keys of the Latin layout.',
        r'<kbd>/</kbd> दाईं Shift के पास है और <kbd>\</kbd> Enter के ऊपर। '
        '<kbd>!</kbd> के लिए Shift + 1 दबाएँ। संख्या-पैड की /, * और अंकों की कुंजियाँ भी काम करती हैं।',
    ),
    'mantra_svara_bn': (
        'bn', 'welcome_bn.htm',
        'Type Sanskrit in Bengali script with Vedic pitch marks and Sāma Veda notation, using the keys of the Latin layout.',
        r'<kbd>/</kbd> ডান Shift-এর পাশে, <kbd>\</kbd> Enter-এর উপরে। '
        '<kbd>!</kbd>-এর জন্য Shift + 1 টিপুন। নিউমেরিক কিপ্যাডের /, * ও সংখ্যার বোতামও কাজ করে।',
    ),
}


def write(path, text):
    path.write_text(text.strip() + '\n', encoding='utf-8')


def xml(path, root):
    ET.indent(root)
    write(path, '<?xml version="1.0" encoding="utf-8"?>\n' + ET.tostring(root, encoding='unicode'))


def manual(filename):
    page = (SOURCE / filename).read_text(encoding='utf-8')
    # The Linux integration is distributed separately in the GitHub repository.
    page = re.sub(r' (?:On |В )?Omarchy.*?</p>', '</p>', page)
    return re.sub(r'<b>Mantra Svara</b>( font)? \(github\.com/[^)]*\)',
                  rf'<a href="{HOME}/tree/main/fonts">Mantra Svara</a>\1', page)


def layout_manual(name, layout):
    lang, filename, _, keys = LAYOUTS[layout]
    page = manual(filename)
    head, content = page.split('<body>')
    head = re.sub(r'<title>.*?</title>', f'<title>{name}</title>', head)
    sections = re.split(r'(?=<h2>)', content.split('</body>')[0])
    if len(sections) != 7 + page.count('<h3>'):
        raise ValueError(f'Unexpected manual structure in {filename}')
    _, install, accents, signs, translit, *_, alt, example, fonts = sections
    install = install.rsplit('<p>', 1)[0].replace('mantra_svara.kmp', layout + '.kmp')
    if lang == 'en':
        # The Hindi and Bengali keyboards have manuals of their own.
        accents = re.sub(r'<p>On the Hindi and Bengali.*?(?=<p><b>)', '', accents, flags=re.S)

    # Limit the side-by-side accent table to the current keyboard.
    def first_columns(match):
        cells = re.findall(r'<t[hd].*?</t[hd]>', match[1])
        if len(cells) != 5:
            raise ValueError(f'Unexpected accent table in {filename}')
        return '<tr>' + ''.join(cells[:3]) + '</tr>'

    accents = re.sub(r'<tr>(.*?)</tr>', first_columns, accents)
    accents = re.sub(r'<p><b>.*?</p>', lambda _: f'<p>{keys}</p>', accents)
    heading, first, _ = signs.split('<h3>', 2)
    signs = heading + first.split('</h3>')[1].lstrip()
    if lang == 'en':
        alt = alt.replace('; they are in the same places on the Latin, Russian and Ukrainian keyboards', '')
        alt = alt.split('<p>On the Ukrainian')[0]
        fonts = re.sub(r'<p>The Hindi and Bengali keyboards type.*?</p>\n?', '', fonts, flags=re.S)
    heading, first, _ = example.split('<p class="big">', 2)
    example = heading + '<p class="big">' + first
    body = '\n\n'.join(s.strip() for s in (
        install, accents, signs, translit, alt, example, fonts))
    return f'{head}<body>\n<h1>{name}</h1>\n{body}\n</body>\n</html>', body


def help_page(path, name, body):
    lang = LAYOUTS[path.stem][0] if path.stem in LAYOUTS else 'en'
    font = {'hi': 'Devanagari', 'bn': 'Bengali'}.get(lang)
    family = f' .mantra-svara {{ font-family: "Mantra Svara {font}", serif; }}' if font else ''
    write(path, f"""<?php
  $pagename = '{name} Keyboard Help';
  $pagetitle = $pagename;
  $pagestyle = '<style>.mantra-svara kbd {{ white-space: nowrap; }} .mantra-svara .big {{ font-size: 1.35em; }}{family}</style>';
  require_once('header.php');
?>
<div class="mantra-svara" lang="{lang}">
{body}
</div>""")


def bundle_project(path):
    # As in release/packages/syriac_aramaic, build the same .kmn files by reference.
    project = ET.Element('KeymanDeveloperProject')
    options = ET.SubElement(project, 'Options')
    ET.SubElement(options, 'BuildPath').text = r'$PROJECTPATH\build'
    ET.SubElement(options, 'CompilerWarningsAsErrors').text = 'True'
    files = ET.SubElement(project, 'Files')
    for layout in [*LAYOUTS, BUNDLE]:
        suffix = '.kps' if layout == BUNDLE else '.kmn'
        prefix = '' if layout == BUNDLE else f'..\\..\\m\\{layout}\\'
        file = ET.SubElement(files, 'File')
        ET.SubElement(file, 'ID').text = 'id_' + layout
        ET.SubElement(file, 'Filename').text = layout + suffix
        ET.SubElement(file, 'Filepath').text = prefix + 'source\\' + layout + suffix
        ET.SubElement(file, 'FileType').text = suffix
    xml(path, project)


def export(destination, layout):
    combined = layout == BUNDLE
    folder = destination / 'release' / ('packages' if combined else 'm') / layout
    src = folder / 'source'
    (src / 'welcome').mkdir(parents=True)
    (src / 'help').mkdir()
    package = ET.parse(SOURCE / 'mantra_svara.kps').getroot()
    keyboards = package.find('Keyboards')
    if combined:
        name = 'Mantra Svara (all five layouts)'
        description = package.findtext('Info/Description')
        bundle_project(folder / (layout + '.kpj'))
        copyfile(SOURCE / 'readme.htm', src / 'readme.htm')
        body = '<p>' + description + '</p>\n<ul>\n'
        for keyboard in keyboards:
            key = keyboard.findtext('ID')
            filename = LAYOUTS[key][1]
            write(src / 'welcome' / filename, manual(filename).replace('mantra_svara.kmp', layout + '.kmp'))
            body += f'  <li><a href="https://help.keyman.com/keyboard/{key}">{keyboard.findtext("Name")}</a></li>\n'
        body += '</ul>'
    else:
        for keyboard in list(keyboards):
            if keyboard.findtext('ID') != layout:
                keyboards.remove(keyboard)
        name = keyboards.findtext('Keyboard/Name')
        lang, _, description, _ = LAYOUTS[layout]
        copyfile(ROOT / 'mantra_svara.kpj', folder / (layout + '.kpj'))
        for suffix in ('.kmn', '.kvks', '.keyman-touch-layout', '.ico'):
            copyfile(SOURCE / (layout + suffix), src / (layout + suffix))
        page, body = layout_manual(name, layout)
        write(src / 'welcome/welcome.htm', page)
        intro = (SOURCE / 'readme.htm').read_text(encoding='utf-8')
        intro = re.search(r'<p lang="' + lang + r'">.*?[.।] (.*?)</p>', intro)
        tip = f'<p lang="{lang}">{intro[1]}</p>' if intro else ''
        write(src / 'readme.htm', f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>{name}</title></head>
<body><h1>{name}</h1><p>{description}</p>{tip}</body></html>''')
        related = ET.Element('RelatedPackages')
        package.insert(list(package).index(keyboards) + 1, related)
        for other in LAYOUTS:
            if other != layout:
                ET.SubElement(related, 'RelatedPackage', ID=other)

    help_page(src / 'help' / (layout + '.php'), name, body)
    package.find('Info/Name').text = name
    package.find('Info/Description').text = description
    package.find('Options/WelcomeFile').text = r'welcome\welcome.htm'
    files = package.find('Files')
    files.clear()
    names = [f'..\\build\\{kb.findtext("ID")}.{ext}' for kb in keyboards for ext in ('kmx', 'kvk', 'js')]
    names.extend('welcome\\' + file.name for file in sorted((src / 'welcome').glob('*.htm')))
    # The Hindi and Bengali keyboards need their fonts to show the svara marks.
    for keyboard in keyboards:
        for tag in ('OSKFont', 'DisplayFont'):
            font = keyboard.find(tag)
            if font is not None:
                font.text = font.text.rsplit('\\', 1)[-1]
                for filename in (font.text, font.text.replace('-Regular', '-Bold')):
                    if filename not in names:
                        names.append(filename)
                        copyfile(ROOT / 'fonts' / filename, src / filename)
    for filename in names + ['readme.htm', r'..\LICENSE.md']:
        ET.SubElement(ET.SubElement(files, 'File'), 'Name').text = filename
    xml(src / (layout + '.kps'), package)
    copyfile(ROOT / 'LICENSE.md', folder / 'LICENSE.md')
    history = (ROOT / 'HISTORY.md').read_text(encoding='utf-8')
    write(folder / 'HISTORY.md', history.replace('# Mantra Svara change history', f'# {name} change history'))
    write(folder / 'README.md', f"""# {name}

{description}

The transliteration rules follow The Heidelberg Input Solution.
Type a vowel followed by / for udātta, \\ for anudātta or ! for pracaya.
The optional [Mantra Svara font]({HOME}/tree/main/fonts) places gāna numbers and lines above their syllables.

## Links

* [Keyboard help](https://help.keyman.com/keyboard/{layout})
* [Mantra Svara project]({HOME})

## Supported platforms

* Windows
* macOS
* Linux
* Web
* Android
* iPhone and iPad

Created by {package.findtext('Info/Author')}. See [LICENSE.md](LICENSE.md) for the MIT license.""")
    print(folder)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('destination', type=Path, help='New directory for the Keyman submission tree')
    dest = parser.parse_args().destination
    dest.mkdir(parents=True, exist_ok=False)
    for item in [*LAYOUTS, BUNDLE]:
        export(dest, item)
