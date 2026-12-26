"""The touch layouts of phones and tablets (source/*.keyman-touch-layout) have the keys of the
on-screen keyboards (source/*.kvks): every key is there, with its key code, its modifiers and its cap,
and there is no key that the desktop keyboard lacks.

KeymanWeb sends a touch key with the modifiers of the layer it is on, or of the layer named in the key.
So the rules of the .kmn files apply on a phone as they do on a desktop, and the typing is the same.
"""
import json
import os
import re
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'source')
KEYBOARDS = ['mantra_svara', 'mantra_svara_ru', 'mantra_svara_uk', 'mantra_svara_hi', 'mantra_svara_bn']
# The keys of the svaras and the danda show the mark in the row of signs and the character among the digits
PLAIN = {'◌̂': '/', '◌̌': '\\', '◌̍': '!', '।': '|'}
# Right Alt + n is the accent of Right Alt + m: one key is enough
SAME = {('RA', 'K_N'): ('RA', 'K_M')}
FRAME = {'K_SHIFT', 'K_BKSP', 'K_ENTER', 'K_LOPT', 'K_NUMLOCK', 'K_SYMBOLS', 'K_LOWER', 'K_SPACE'}


def modifiers(layer):
    """As KeymanWeb reads the name of a layer. Caps Lock gives the capitals of Shift."""
    return ('RA' if 'rightalt' in layer else '') + ('S' if 'shift' in layer or layer == 'caps' else '')


def desktop(keyboard):
    page = open(os.path.join(SOURCE, keyboard + '.kvks'), encoding='utf-8').read()
    keys = {}
    for shift, layer in re.findall(r'<layer shift="(\w*)">(.*?)</layer>', page, re.S):
        mods = {'': '', 'S': 'S', 'RA': 'RA', 'SRA': 'RAS'}[shift]
        for code, cap in re.findall(r'<key vkey="(\w+)">(.*?)</key>', layer):
            keys[mods, code] = cap.replace('&lt;', '<').replace('&gt;', '>').replace('&amp;', '&')
    return keys


def touch(keyboard):
    """Every key and every key under a held key: (platform, layer, layers of the platform, key)"""
    layout = json.load(open(os.path.join(SOURCE, keyboard + '.keyman-touch-layout'), encoding='utf-8'))
    for name, platform in layout.items():
        layers = [layer['id'] for layer in platform['layer']]
        for layer in platform['layer']:
            for row in layer['row']:
                for key in row['key']:
                    for each in [key, *key.get('sk', [])]:
                        yield name, layer['id'], layers, each


checks = bad = 0


def check(ok, *message):
    global checks, bad
    checks += 1
    if not ok:
        bad += 1
        print('FAIL', *message)


for keyboard in KEYBOARDS:
    caps = desktop(keyboard)
    found = {}
    for platform, layer, layers, key in touch(keyboard):
        where = (keyboard, platform, layer, key.get('id'), key.get('text'))
        if 'nextlayer' in key:
            check(key['nextlayer'] in layers, *where, 'goes to a layer that is not there:', key['nextlayer'])
        if 'id' not in key or key['id'] in FRAME:
            continue
        code = modifiers(key.get('layer', layer)), key['id']
        found.setdefault(platform, set()).add(code)
        check(code in caps, *where, 'is not a key of the desktop keyboard')
        if code in caps:
            check(key['text'] in (caps[code], PLAIN.get(caps[code])), *where, 'has the cap', key['text'], 'for', caps[code])
        if layer == 'shift' and 'layer' not in key and caps.get(code, ' ')[0].isalpha():
            check(key.get('nextlayer') == 'default', *where, 'keeps Shift on after a letter')
    for platform, codes in found.items():
        for code, cap in caps.items():
            check(code in codes or SAME.get(code) in codes and caps[SAME[code]] == cap,
                  keyboard, platform, 'has no key for', '+'.join(code), cap)
print(checks, 'checks,', bad, 'failed')
sys.exit(bad > 0)
