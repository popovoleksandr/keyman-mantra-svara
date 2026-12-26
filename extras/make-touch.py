#!/usr/bin/env python3
"""Make the touch layouts for phones and tablets (source/*.keyman-touch-layout).

The five layouts have one plan: a row of signs, three rows of letters and the
row with the space bar, then a layer of digits and a layer of accents. The keys
send the key codes of the desktop keyboards, so the rules in the .kmn files
apply as they are and the typing is the same. The key caps of the letters and of
the sign row are those of the on-screen keyboards (source/*.kvks).
"""
import json
import re
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / 'source'
KEY, PAD = 100, 15  # KeymanWeb's width of a key and of the gap before it
FRAME = 157         # the widest Shift and Backspace: a key and a half

# A key is written as its code, with the modifiers in front: S+K_1, RA+K_6, RAS+K_9.
MODS = {'': 'default', 'S': 'shift', 'RA': 'rightalt', 'RAS': 'rightalt-shift'}
# The modifiers that a layer sends by itself. The caps layer sends Caps Lock.
OWN = {'default': '', 'shift': 'S', 'caps': None, 'numeric': '', 'symbol': ''}

ROWS = ('BKQUOTE 1 2 3 4 5 6 7 8 9 0 HYPHEN EQUAL', 'LBRKT RBRKT BKSLASH COLON QUOTE COMMA PERIOD SLASH')
US = {}
for plain, shifted, row in zip(("`1234567890-=", "[]\\;',./"), ('~!@#$%^&*()_+', '{}|:"<>?'), ROWS):
    for a, b, name in zip(plain, shifted, row.split()):
        US[a], US[b] = 'K_' + name, 'S+K_' + name
# The Russian and Ukrainian layouts: \ with / on Shift, full stop with comma on Shift
CYRILLIC = {"'": 'RA+K_QUOTE', '[': 'RA+K_LBRKT', ']': 'RA+K_RBRKT'}
for a, b, name in zip('`1234567890-=\\.', '~!"№;%:?*()_+/,', (ROWS[0] + ' BKSLASH SLASH').split()):
    CYRILLIC[a], CYRILLIC[b] = 'K_' + name, 'S+K_' + name

DANDA = 'RA+K_BKSLASH'
# Right Alt: an accent on the character before. ◌̀ ◌́ ◌̂ ◌̌ ◌̃ ◌̄ ◌̆ ◌̇ ◌̈ ◌̊ and ◌̐ ◌̍ ◌̣ ◌̧ ◌̨ ʿ ʾ
ACCENTS = ['RA+K_BKQUOTE', 'RA+K_SLASH', 'RA+K_6', 'RA+K_V', 'RAS+K_BKQUOTE', 'RA+K_HYPHEN', 'RA+K_U', 'RA+K_M',
           'RA+K_COLON', 'RA+K_O']
MORE = ['RAS+K_C', 'RA+K_1', 'RA+K_PERIOD', 'RA+K_COMMA', 'RAS+K_9', 'RA+K_9', 'RA+K_0']
DIGITS = ['K_' + digit for digit in '1234567890']
LATIN_DIGITS = ['RA+' + code for code in DIGITS]

QWERTY = ['Q W E R T Y U I O P', 'A S D F G H J K L', 'Z X C V B N M']
LATIN = dict(
    chars=US, letters=QWERTY, caps=True, hold={},
    signs=['K_BKQUOTE', 'S+K_BKQUOTE', 'S+K_HYPHEN', 'K_QUOTE', 'K_HYPHEN', 'S+K_EQUAL', 'S+K_BKSLASH', 'K_SLASH',
           'K_BKSLASH', 'S+K_1'],
    numeric=['*()+-/\\|!?', '"\':;^_=&'],
    symbol=[ACCENTS, [*MORE, '@', '#', '$'], [*'[]{}<>%']],
)
# Devanagari and Bengali have no capitals; the Shift layer is there for the M of om.
INDIC = dict(LATIN, caps=False, symbol=[LATIN_DIGITS, [*'@#$%[]{}<>'], [DANDA]])
CYRILLIC_SIGNS = ['K_BKQUOTE', 'S+K_BKQUOTE', 'S+K_HYPHEN', 'RA+K_QUOTE', 'K_HYPHEN', 'S+K_EQUAL', DANDA, 'S+K_BKSLASH',
                  'K_BKSLASH', 'S+K_1']
CYRILLIC_NUMERIC = ['*()+-/\\=!?', [*'"\':;_№%', DANDA]]
RUSSIAN = dict(
    chars=CYRILLIC, caps=True, signs=CYRILLIC_SIGNS, numeric=CYRILLIC_NUMERIC,
    # ъ is under ь, as on the Russian keyboards of phones
    letters=['Q W E R T Y U I O P LBRKT', 'A S D F G H J K L COLON QUOTE', 'Z X C V B N M COMMA PERIOD'],
    hold={'K_M': ['K_RBRKT']},
    symbol=[ACCENTS, MORE, ['[', ']', DANDA]],
)
UKRAINIAN = dict(
    RUSSIAN,
    letters=['Q W E R T Y U I O P LBRKT RBRKT', 'A S D F G H J K L COLON QUOTE', 'Z X C V B N M COMMA PERIOD'],
    # Right Alt + г is ґ: hold г. It has no accent of its own on this keyboard.
    hold={'K_U': ['RA+K_U']},
    symbol=[[code for code in ACCENTS if code != 'RA+K_U'], [*MORE, 'RA+K_U', 'RAS+K_U'], ['[', ']', DANDA]],
)
KEYBOARDS = {'mantra_svara': LATIN, 'mantra_svara_ru': RUSSIAN, 'mantra_svara_uk': UKRAINIAN,
             'mantra_svara_hi': INDIC, 'mantra_svara_bn': INDIC}


def key_caps(name):
    """The key caps of the on-screen keyboard: {modifiers: {key: cap}}, and its font"""
    page = (SOURCE / (name + '.kvks')).read_text(encoding='utf-8')
    caps = {}
    for shift, keys in re.findall(r'<layer shift="(\w*)">(.*?)</layer>', page, re.S):
        mods = {'': '', 'S': 'S', 'RA': 'RA', 'SRA': 'RAS'}[shift]
        caps[mods] = {key: cap.replace('&lt;', '<').replace('&gt;', '>').replace('&amp;', '&')
                      for key, cap in re.findall(r'<key vkey="(\w+)">(.*?)</key>', keys)}
    return caps, re.search(r'fontname="(.*?)"', page)[1]


def units(keys):
    return keys * (KEY + PAD)


def fill(keys, columns):
    """Widen the keys of a short row to the width of the layer"""
    width = units(columns) // len(keys) - PAD
    if width != KEY:
        for key in keys:
            key['width'] = str(width)
    return keys


def centre(keys, columns):
    free = units(columns - len(keys))
    if free:
        keys[0]['pad'] = str(PAD + free // 2)
        keys.append({'width': '10', 'sp': '10'})  # KeymanWeb stretches the last key of a row
    return keys


def frame(left, keys, right, columns):
    """Keys between two frame keys, such as Shift and Backspace"""
    free = units(columns - len(keys))
    width = min(free // 2 - PAD, FRAME)
    left['width'] = right['width'] = str(width)
    gap = free - 2 * (width + PAD)
    if gap > 1:
        keys[0]['pad'] = str(PAD + gap // 2)
        right['pad'] = str(PAD + gap - gap // 2)
    return [left, *keys, right]


def special(code, text, nextlayer=None, active=False):
    key = {'id': code, 'text': text}
    if nextlayer:
        key['nextlayer'] = nextlayer
    key['sp'] = '2' if active else '1'
    return key


class Layout:
    def __init__(self, name):
        self.plan = KEYBOARDS[name]
        self.caps, self.font = key_caps(name)

    def key(self, code, layer):
        """A key that sends the same code on whichever layer it is shown"""
        mods, _, name = code.rpartition('+')
        key = {'id': name, 'text': self.caps[mods][name]}
        if OWN[layer] != mods:
            key['layer'] = MODS[mods]
        return key

    def char(self, item, layer):
        """A key of the digit and accent layers, given as its character or its code. The keys of the
        svaras and the danda show their characters there: / \\ ! |"""
        if len(item) > 1:
            return self.key(item, layer)
        key = self.key(self.plan['chars'][item], layer)
        if key['text'][0] in '◌।':
            key['text'] = item
        return key

    def letter(self, name, layer):
        """A letter takes the modifiers of its layer; so does the key under it"""
        shifted = layer != 'default'
        key = {'id': name, 'text': self.caps['S' if shifted else ''][name]}
        held = [code.replace('+', 'S+') if shifted else code for code in self.plan['hold'].get(name, [])]
        if held:
            key['sk'] = [self.key(code, layer) if '+' in code else self.letter(code, layer) for code in held]
        if layer == 'shift':
            # Shift is for one letter. The signs leave it on, so that Shift . S gives Ṣ.
            for each in [key, *key.get('sk', [])]:
                each['nextlayer'] = 'default'
        return key

    def space_row(self, layer, columns, switch):
        total = units(columns)
        comma, stop = (self.char(c, layer) for c in ',.')
        widths = [(switch, .13), (special('K_LOPT', '*Menu*'), .10), (comma, .10), (stop, .10),
                  (special('K_ENTER', '*Enter*'), .15)]
        for key, share in widths:
            key['width'] = str(round(total * share) - PAD)
        space = {'id': 'K_SPACE', 'text': '',
                 'width': str(total - sum(int(key['width']) for key, _ in widths) - 6 * PAD)}
        return [switch, widths[1][0], comma, space, stop, widths[4][0]]

    def letters(self, layer):
        rows = [row.split() for row in self.plan['letters']]
        columns = max(len(row) for row in rows)
        first, second, third = ([self.letter('K_' + name, layer) for name in row] for row in rows)
        shift = {'default': special('K_SHIFT', '*Shift*', 'shift'),
                 'shift': special('K_SHIFT', '*Shift*', 'default', active=True),
                 'caps': special('K_SHIFT', '*ShiftLock*', 'default', active=True)}[layer]
        return [fill([self.key(code, layer) for code in self.plan['signs']], columns),
                centre(first, columns), centre(second, columns),
                frame(shift, third, special('K_BKSP', '*BkSp*'), columns),
                self.space_row(layer, columns, special('K_NUMLOCK', '*123*', 'numeric'))]

    def signs(self, layer, rows, switch):
        first, second, third = ([self.char(item, layer) for item in row] for row in rows)
        return [centre(first, 10), centre(second, 10), frame(switch, third, special('K_BKSP', '*BkSp*'), 10),
                self.space_row(layer, 10, special('K_LOWER', '*abc*', 'default'))]

    def layers(self):
        yield 'default', self.letters('default')
        yield 'shift', self.letters('shift')
        if self.plan['caps']:
            yield 'caps', self.letters('caps')
        yield 'numeric', self.signs('numeric', [DIGITS, *self.plan['numeric']],
                                    special('K_SYMBOLS', '*Symbol*', 'symbol'))
        yield 'symbol', self.signs('symbol', self.plan['symbol'], special('K_NUMLOCK', '*123*', 'numeric'))

    def phone(self):
        phone = {} if self.font == 'Segoe UI' else {'font': self.font}
        phone['layer'] = [{'id': layer, 'row': [{'id': n, 'key': keys} for n, keys in enumerate(rows, 1)]}
                          for layer, rows in self.layers()]
        return phone


if __name__ == '__main__':
    for keyboard in KEYBOARDS:
        # A phone layout serves tablets too
        text = json.dumps({'phone': Layout(keyboard).phone()}, ensure_ascii=False, indent=2)
        (SOURCE / (keyboard + '.keyman-touch-layout')).write_text(text + '\n', encoding='utf-8')
